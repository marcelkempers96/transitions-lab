/*
 * Newsletter signup endpoint, Cloudflare Pages Function port.
 *
 * POST /api/subscribe with { email, source? }
 *   → 200 { ok: true } on new signup
 *   → 200 { ok: true, already: true } if already on the list
 *   → 400 { error } on validation error
 *   → 500 / 502 on config / store failures
 *
 * Requires env var SUBSCRIBER_GITHUB_TOKEN (fine-grained PAT with
 * Contents: Read/Write on the repo).
 *
 * Writes to data/subscribers.json in this repo via the GitHub Contents API,
 * identical to the Vercel implementation.
 */

import {
  REPO, BRANCH, GH_API,
  b64encode, b64decode,
  json, noContent, ghHeaders,
} from './_shared.js';

const PATH = 'data/subscribers.json';
const UA   = 'transitionslab-subscribe/1.0';
const EMAIL_RE = /^[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}$/i;

const CORS = {
  'Access-Control-Allow-Origin':  '*',
  'Access-Control-Allow-Methods': 'POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
};

export async function onRequestOptions(){
  return noContent(CORS);
}

export async function onRequestPost({ request, env }){
  const token = env.SUBSCRIBER_GITHUB_TOKEN;
  if (!token) return json(500, { error: 'Signup store not configured' }, CORS);

  let body = {};
  try { body = await request.json(); } catch(_){}
  const emailRaw = (body && typeof body.email === 'string') ? body.email : '';
  const source   = (body && typeof body.source === 'string') ? body.source.slice(0, 120) : '';

  const email = emailRaw.trim().toLowerCase();
  if (!email || email.length > 254 || !EMAIL_RE.test(email)){
    return json(400, { error: 'Please enter a valid email address.' }, CORS);
  }

  const headers = ghHeaders(token, UA);

  // 1. Read the current file (if any) to get sha + list.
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

  if (current.some(x => x && x.email === email)){
    return json(200, { ok: true, already: true }, CORS);
  }

  current.push({ email, at: new Date().toISOString(), source: source || null });

  const put = {
    message: `signup: ${email}`,
    content: b64encode(JSON.stringify(current, null, 2) + '\n'),
    branch: BRANCH,
    committer: { name: 'Transitions Lab signup', email: 'marcel@transitionslab.org' },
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

export async function onRequest({ request }){
  // Anything that is not POST or OPTIONS.
  return json(405, { error: 'POST only' }, CORS);
}
