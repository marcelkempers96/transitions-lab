/*
 * Join / applications endpoint, Cloudflare Pages Function.
 *
 * POST /api/join with {
 *   name, email, role, cvUrl?, linkedin?, message?
 * }
 *   → 200 { ok: true } on new application
 *   → 400 { error } on validation error
 *   → 500 / 502 on config / store failures
 *
 * Requires env var SUBSCRIBER_GITHUB_TOKEN (same token subscribe uses).
 *
 * Writes to data/applicants.json in this repo via the GitHub Contents API.
 * Shape: [{ name, email, role, cvUrl, linkedin, message, at }].
 */

import {
  REPO, BRANCH, GH_API,
  b64encode, b64decode,
  json, noContent, ghHeaders,
} from './_shared.js';

const PATH = 'data/applicants.json';
const UA   = 'transitionslab-join/1.0';
const EMAIL_RE = /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i;
const URL_RE   = /^https?:\/\/[^\s]+$/i;

// Named roles plus the open-interest roles. 2027 opens new programme
// manager slots (Energy, WASH, Gender/Migration/Finance, Healthcare)
// alongside a catch-all for the existing four programmes. The old
// combined 2026 PM slugs are kept for applications already in flight.
const ALLOWED_ROLES = new Set([
  'communications',
  // 2027 generic programme manager (applicant picks focus programmes via the form)
  'program-manager',
  // 2027 individual programme managers
  'program-manager-energy-systems',
  'program-manager-wash',
  'program-manager-gender-migration-finance',
  'program-manager-healthcare',
  'program-manager-existing',
  // 2026 combined programme managers (kept for backwards compatibility)
  'program-manager-energy-water',
  'program-manager-emobility-agriculture',
  'program-manager-industry-healthcare',
  // open-interest roles
  'volunteer',
  'outreach',
  'data-analysis',
  'verification',
  'editor',
  'publisher',
  'other',
]);

// The eight 2027 research programmes an applicant can pick up to two of
// as their focus. Anything not in this set is discarded on write.
const ALLOWED_FOCUS = new Set([
  'industry',
  'e-mobility',
  'energy',
  'wash',
  'agriculture',
  'ai-digital',
  'gender-migration-finance',
  'healthcare',
]);

const CORS = {
  'Access-Control-Allow-Origin':  '*',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
};

function s(v, max){
  if (typeof v !== 'string') return '';
  return v.trim().slice(0, max);
}

export async function onRequestOptions(){
  return noContent(CORS);
}

export async function onRequestPost({ request, env }){
  const token = env.SUBSCRIBER_GITHUB_TOKEN;
  if (!token) return json(500, { error: 'Application store not configured' }, CORS);

  let body = {};
  try { body = await request.json(); } catch(_){}

  const name    = s(body && body.name,     120);
  const email   = s(body && body.email,    254).toLowerCase();
  const role    = s(body && body.role,      80);
  const cvUrl   = s(body && body.cvUrl,    512);
  const linkedin= s(body && body.linkedin, 512);
  const message = s(body && body.message, 4000);
  // focus areas: max 2, filtered against the allowlist
  const focusAreas = Array.isArray(body && body.focusAreas)
    ? Array.from(new Set(body.focusAreas
        .filter(x => typeof x === 'string')
        .map(x => x.trim().toLowerCase())
        .filter(x => ALLOWED_FOCUS.has(x))))
      .slice(0, 2)
    : [];
  // CV file upload: {name, type, size, dataBase64}. Validated and, where
  // present, written to data/applicant-cvs/ via the same GitHub API. The
  // final path is recorded on the application row (cvFilePath) so admin
  // can link straight to it.
  const cvFile = (body && body.cvFile && typeof body.cvFile === 'object') ? body.cvFile : null;
  const ALLOWED_CV_TYPES = new Set([
    'application/pdf',
    'application/msword',
    'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
  ]);
  if (cvFile){
    if (typeof cvFile.dataBase64 !== 'string' || !cvFile.dataBase64){
      return json(400, { error: 'CV file could not be read.' }, CORS);
    }
    const approxBytes = Math.ceil(cvFile.dataBase64.length * 0.75);
    if (approxBytes > 5 * 1024 * 1024){
      return json(400, { error: 'CV file must be 5 MB or smaller.' }, CORS);
    }
    if (cvFile.type && !ALLOWED_CV_TYPES.has(cvFile.type)){
      return json(400, { error: 'CV file must be a PDF, DOC or DOCX.' }, CORS);
    }
  }

  if (!name)  return json(400, { error: 'Please tell us your name.' }, CORS);
  if (!email || email.length > 254 || !EMAIL_RE.test(email)){
    return json(400, { error: 'Please enter a valid email address.' }, CORS);
  }
  if (!ALLOWED_ROLES.has(role)){
    return json(400, { error: 'Please pick one of the listed roles.' }, CORS);
  }
  if (cvUrl   && !URL_RE.test(cvUrl))   return json(400, { error: 'CV link must start with http(s)://' }, CORS);
  if (linkedin&& !URL_RE.test(linkedin))return json(400, { error: 'LinkedIn link must start with http(s)://' }, CORS);
  if (!cvUrl && !linkedin && !message){
    return json(400, { error: 'Add a short message, a CV link, or a LinkedIn URL so we can learn about you.' }, CORS);
  }

  const headers = ghHeaders(token, UA);

  // 1. Read current file.
  let sha = null;
  let current = [];
  try {
    const r = await fetch(`${GH_API}/repos/${REPO}/contents/${PATH}?ref=${BRANCH}`, { headers });
    if (r.ok){
      const j = await r.json();
      sha = j.sha;
      try {
        current = JSON.parse(b64decode(j.content.replace(/\n/g, '')));
        if (!Array.isArray(current)) current = [];
      } catch(_){ current = []; }
    } else if (r.status !== 404){
      return json(502, { error: 'Store read failed' }, CORS);
    }
  } catch(_){
    return json(502, { error: 'Store unreachable' }, CORS);
  }

  // Simple de-dupe: same email + same role within the last 48 hours is
  // treated as a duplicate so a double-submit doesn't fill the table.
  const dayMs = 86400000;
  const cutoff = Date.now() - 2 * dayMs;
  const dup = current.some(x => x && x.email === email && x.role === role && new Date(x.at || 0).getTime() > cutoff);
  if (dup){
    return json(200, { ok: true, already: true }, CORS);
  }

  // Upload the CV file first (if any) so its path can be stored on the
  // application row. Filename: data/applicant-cvs/<timestamp>-<email>.<ext>.
  let cvFilePath = null;
  if (cvFile){
    const safeEmail = email.replace(/[^a-z0-9._-]+/gi, '_').slice(0, 64);
    const ext = (cvFile.type === 'application/pdf')
      ? 'pdf'
      : (cvFile.type === 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' ? 'docx' : 'doc');
    const stamp = new Date().toISOString().replace(/[:.]/g, '-');
    cvFilePath = `data/applicant-cvs/${stamp}-${safeEmail}.${ext}`;
    const upload = {
      message: `join cv: ${email}`,
      content: cvFile.dataBase64,
      branch: BRANCH,
      committer: { name: 'Transitions Lab join', email: 'marcel@transitionslab.org' },
    };
    try {
      const u = await fetch(`${GH_API}/repos/${REPO}/contents/${cvFilePath}`, {
        method: 'PUT',
        headers: Object.assign({}, headers, { 'Content-Type': 'application/json' }),
        body: JSON.stringify(upload),
      });
      if (!u.ok){
        const txt = await u.text();
        return json(502, { error: 'CV upload failed', detail: txt.slice(0, 200) }, CORS);
      }
    } catch(_){
      return json(502, { error: 'CV upload unreachable' }, CORS);
    }
  }

  current.push({
    name, email, role,
    cvUrl:    cvUrl    || null,
    linkedin: linkedin || null,
    message:  message  || null,
    focusAreas: focusAreas.length ? focusAreas : null,
    cvFilePath: cvFilePath,
    at: new Date().toISOString(),
  });

  const put = {
    message: `join: ${email} → ${role}`,
    content: b64encode(JSON.stringify(current, null, 2) + '\n'),
    branch: BRANCH,
    committer: { name: 'Transitions Lab join', email: 'marcel@transitionslab.org' },
  };
  if (sha) put.sha = sha;

  try {
    const pr = await fetch(`${GH_API}/repos/${REPO}/contents/${PATH}`, {
      method: 'PUT',
      headers: Object.assign({}, headers, { 'Content-Type': 'application/json' }),
      body: JSON.stringify(put),
    });
    if (!pr.ok){
      const text = await pr.text();
      return json(502, { error: 'Store write failed', detail: text.slice(0, 200) }, CORS);
    }
  } catch(_){
    return json(502, { error: 'Store unreachable' }, CORS);
  }

  return json(200, { ok: true }, CORS);
}

export async function onRequest(){
  return json(405, { error: 'POST only' }, CORS);
}
