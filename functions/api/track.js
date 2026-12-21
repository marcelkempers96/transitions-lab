/*
 * Page-view tracker, Cloudflare Pages Function port.
 *
 * POST /api/track with { path, source?, ref? }
 *   → 200 { ok: true }                 — counted
 *   → 200 { ok: true, skipped: ... }   — quietly skipped (never blocks the page)
 *   → 403                              — origin not allowed
 *
 * Writes to data/visits.json in this repo via the GitHub Contents API,
 * identical file shape to the Vercel implementation:
 *   { days: { "YYYY-MM-DD": { total, pages, sources, countries, hours } } }
 *
 * Country comes from Cloudflare's own CF-IPCountry header rather than
 * X-Vercel-IP-Country.
 */

import {
  REPO, BRANCH, GH_API,
  b64encode, b64decode,
  json, noContent, ghHeaders,
} from './_shared.js';

const PATH = 'data/visits.json';
const UA   = 'transitionslab-track/1.0';

const ALLOWED_HOSTS = new Set([
  'transitionslab.org',
  'www.transitionslab.org',
  'localhost',
  '127.0.0.1',
]);

const KNOWN_SOURCES = new Set([
  'direct','google','bing','duckduckgo','yahoo','ecosia','brave',
  'twitter','linkedin','facebook','reddit','substack','youtube',
  'github','hackernews','medium','mastodon','bluesky','threads',
  'instagram','whatsapp','telegram','email','rss','internal',
]);

function allowedOrigin(originStr){
  try {
    const h = new URL(originStr).hostname.toLowerCase();
    if (ALLOWED_HOSTS.has(h)) return true;
    // Cloudflare Pages preview deploys: *.pages.dev.
    if (/\.pages\.dev$/.test(h)) return true;
    // Keep .vercel.app recognised during the cutover so the old deploy
    // still reports in while DNS propagates.
    if (/\.vercel\.app$/.test(h)) return true;
    return false;
  } catch(_){ return false; }
}

function corsFor(origin){
  const h = {
    'Vary': 'Origin',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
    'Access-Control-Allow-Headers': 'Content-Type',
  };
  if (origin && allowedOrigin(origin)) h['Access-Control-Allow-Origin'] = origin;
  return h;
}

function cleanPath(raw){
  if (typeof raw !== 'string') return '/';
  let p = raw.trim();
  if (!p || p[0] !== '/') return '/';
  p = p.split('#')[0].split('?')[0];
  if (p.length > 200) p = p.slice(0, 200);
  if (p.length > 1 && p.endsWith('/')) p = p.replace(/\/+$/, '');
  return p || '/';
}

function cleanSource(raw){
  if (typeof raw !== 'string') return 'direct';
  const s = raw.trim().toLowerCase().slice(0, 60);
  if (!s) return 'direct';
  if (KNOWN_SOURCES.has(s)) return s;
  if (/^[a-z0-9.\-]{3,60}$/.test(s) && s.includes('.')) return s;
  return 'other';
}

function todayUTC(){ return new Date().toISOString().slice(0, 10); }
function hourUTC(){  return String(new Date().getUTCHours()); }
function sleep(ms){  return new Promise(r => setTimeout(r, ms)); }

// Bot / scraper user-agent patterns. Case-insensitive match - if the
// UA contains any of these tokens the hit is skipped (counted as a bot,
// never added to the public totals). Keeps the admin-dashboard numbers
// close to real humans.
const BOT_PATTERNS = [
  'bot','spider','crawler','crawling','scrape','scraper',
  // Named AI / search crawlers
  'claude','claudebot','claude-web','gptbot','chatgpt','openai',
  'anthropic','perplexity','perplexitybot','applebot','bingbot',
  'googlebot','duckduckbot','baiduspider','yandex','sogou','ahrefs',
  'semrush','mj12','dotbot','facebookexternalhit','meta-external',
  'twitterbot','linkedinbot','slackbot','discordbot','telegrambot',
  'whatsapp','pinterest','embedly','skypeuripreview','vkshare',
  'w3c_validator','lighthouse','headlesschrome','phantomjs',
  'puppeteer','playwright','selenium','curl','wget','python-requests',
  'go-http-client','node-fetch','axios','okhttp','ia_archiver',
  'archive.org','archive_bot','ccbot','sitemap','pingdom','uptime',
  'preview','prerender','rendertron',
];

function looksLikeBot(ua){
  if (!ua) return true; // no UA at all = bot
  const l = ua.toLowerCase();
  if (l.length < 12) return true;
  for (let i = 0; i < BOT_PATTERNS.length; i++){
    if (l.includes(BOT_PATTERNS[i])) return true;
  }
  return false;
}

export async function onRequestOptions({ request }){
  const origin = request.headers.get('origin') || '';
  return noContent(corsFor(origin));
}

export async function onRequestPost({ request, env }){
  const origin = request.headers.get('origin') || '';
  const cors   = corsFor(origin);

  if (origin && !allowedOrigin(origin)){
    return json(403, { error: 'origin not allowed' }, cors);
  }

  const token = env.SUBSCRIBER_GITHUB_TOKEN;
  if (!token) return json(500, { error: 'store not configured' }, cors);

  // Bot / scraper filter. The /api/track endpoint only gets called by
  // the beacon JS on real pages, but bots that execute JS (headless
  // browsers, LLM crawlers) also fire the beacon. We reject anything
  // with a bot-looking user agent so the public dashboard shows real
  // visitors, not Claude/Googlebot/Perplexity/scrapers.
  const ua = request.headers.get('user-agent') || '';
  if (looksLikeBot(ua)){
    return json(200, { ok: true, skipped: 'bot' }, cors);
  }

  // Body is small (< 4 KiB) by design; a malformed body degrades to a
  // quiet skip.
  let body = {};
  try {
    const raw = await request.text();
    if (raw && raw.length < 4096) body = JSON.parse(raw);
  } catch(_){}

  const path   = cleanPath(body && body.path);
  const source = cleanSource(body && body.source);
  const cc     = (request.headers.get('cf-ipcountry') || '').toUpperCase();
  const country = /^[A-Z]{2}$/.test(cc) ? cc : 'XX';
  const day    = todayUTC();
  const hour   = hourUTC();

  const headers = ghHeaders(token, UA);

  const MAX_TRIES = 4;
  for (let attempt = 0; attempt < MAX_TRIES; attempt++){
    let sha = null;
    let data = { days: {} };

    try {
      const r = await fetch(`${GH_API}/repos/${REPO}/contents/${PATH}?ref=${BRANCH}`, { headers });
      if (r.ok){
        const j = await r.json();
        sha = j.sha;
        try {
          const parsed = JSON.parse(b64decode(j.content.replace(/\n/g, '')));
          if (parsed && typeof parsed === 'object'){
            data = parsed;
            if (!data.days || typeof data.days !== 'object') data.days = {};
          }
        } catch(_){ /* keep empty */ }
      } else if (r.status !== 404){
        return json(200, { ok: true, skipped: 'read' }, cors);
      }
    } catch(_){
      return json(200, { ok: true, skipped: 'network' }, cors);
    }

    const bucket = data.days[day] || { total: 0, pages: {}, sources: {}, countries: {}, hours: {} };
    bucket.total              = (bucket.total|0) + 1;
    bucket.pages[path]        = (bucket.pages[path]|0) + 1;
    bucket.sources[source]    = (bucket.sources[source]|0) + 1;
    bucket.countries[country] = (bucket.countries[country]|0) + 1;
    bucket.hours[hour]        = (bucket.hours[hour]|0) + 1;
    data.days[day] = bucket;

    const put = {
      message: `track: ${day} ${path} (${source}) [skip ci]`,
      content: b64encode(JSON.stringify(data) + '\n'),
      branch: BRANCH,
      committer: { name: 'Transitions Lab tracker', email: 'marcel@transitionslab.org' },
    };
    if (sha) put.sha = sha;

    try {
      const pr = await fetch(`${GH_API}/repos/${REPO}/contents/${PATH}`, {
        method: 'PUT',
        headers: Object.assign({}, headers, { 'Content-Type': 'application/json' }),
        body: JSON.stringify(put),
      });
      if (pr.ok) return json(200, { ok: true }, cors);
      if (pr.status === 409 || pr.status === 422){
        await sleep(80 + Math.floor(Math.random() * 160) * (attempt + 1));
        continue;
      }
      return json(200, { ok: true, skipped: 'write' }, cors);
    } catch(_){
      return json(200, { ok: true, skipped: 'network' }, cors);
    }
  }

  return json(200, { ok: true, skipped: 'contended' }, cors);
}

export async function onRequest({ request }){
  const origin = request.headers.get('origin') || '';
  return json(405, { error: 'POST only' }, corsFor(origin));
}
