/*
 * Admin data endpoint, Cloudflare Pages Function port.
 *
 * GET /api/admin-data?key=XXXX   (or Authorization: Bearer XXXX)
 *   → 200 { ok, updatedAt, subscribers, visits: {...} }
 *   → 401 on wrong key
 *   → 500 / 502 on config / store failures
 *
 * Requires env vars ADMIN_KEY and SUBSCRIBER_GITHUB_TOKEN.
 */

import {
  REPO, BRANCH, GH_API,
  b64decode,
  json, noContent, ghHeaders, constantTimeEq,
} from './_shared.js';

const UA = 'transitionslab-admin/1.0';

const CORS = {
  'Access-Control-Allow-Origin':  '*',
  'Access-Control-Allow-Methods': 'GET, OPTIONS',
  'Access-Control-Allow-Headers': 'Authorization, Content-Type',
};

async function readFile(path, headers){
  const r = await fetch(`${GH_API}/repos/${REPO}/contents/${path}?ref=${BRANCH}`, { headers });
  if (r.status === 404) return null;
  if (!r.ok) throw new Error('read ' + path + ' failed: ' + r.status);
  const j = await r.json();
  try {
    return JSON.parse(b64decode(j.content.replace(/\n/g, '')));
  } catch(_){ return null; }
}

function daysAgoUTC(n){
  const d = new Date();
  d.setUTCDate(d.getUTCDate() - n);
  return d.toISOString().slice(0, 10);
}

function datesInRange(fromDate, toDate){
  const out = [];
  const start = new Date(fromDate + 'T00:00:00Z');
  const end   = new Date(toDate   + 'T00:00:00Z');
  for (let d = new Date(start); d <= end; d.setUTCDate(d.getUTCDate() + 1)){
    out.push(d.toISOString().slice(0, 10));
  }
  return out;
}

function summariseVisits(raw){
  const days = (raw && raw.days) || {};
  const dates = Object.keys(days).sort();
  const today = new Date().toISOString().slice(0, 10);

  let total = 0;
  const pages     = {};
  const sources   = {};
  const countries = {};
  const hours     = new Array(24).fill(0);

  for (const date of dates){
    const b = days[date] || {};
    total += (b.total|0);
    const addInto = (dst, src) => {
      if (!src) return;
      for (const k of Object.keys(src)) dst[k] = (dst[k]|0) + (src[k]|0);
    };
    addInto(pages,     b.pages);
    addInto(sources,   b.sources);
    addInto(countries, b.countries);
    if (b.hours){
      for (const h of Object.keys(b.hours)){
        const i = parseInt(h, 10);
        if (i >= 0 && i < 24) hours[i] += (b.hours[h]|0);
      }
    }
  }

  const sumRange = (from) => {
    let s = 0;
    for (const d of datesInRange(from, today)){
      s += ((days[d] && days[d].total)|0);
    }
    return s;
  };

  const todayCount = (days[today] && days[today].total)|0;
  const last7      = sumRange(daysAgoUTC(6));
  const last30     = sumRange(daysAgoUTC(29));

  const daysTracked = dates.length;
  const avgPerDay   = daysTracked ? Math.round(total / daysTracked) : 0;

  const sortDesc = (obj, limit) => {
    const entries = Object.keys(obj).map(k => [k, obj[k]|0]);
    entries.sort((a, b) => b[1] - a[1]);
    return typeof limit === 'number' ? entries.slice(0, limit) : entries;
  };

  const daily = datesInRange(daysAgoUTC(29), today).map(d => [d, ((days[d] && days[d].total)|0)]);

  return {
    total, today: todayCount, last7, last30,
    avgPerDay, daysTracked,
    pages:     sortDesc(pages, 50),
    sources:   sortDesc(sources),
    countries: sortDesc(countries),
    hours, daily,
  };
}

export async function onRequestOptions(){
  return noContent(CORS);
}

export async function onRequestGet({ request, env }){
  const expected = env.ADMIN_KEY;
  if (!expected) return json(500, { error: 'admin key not configured' }, CORS);

  const url = new URL(request.url);
  const q   = url.searchParams.get('key') || '';
  const auth = (request.headers.get('authorization') || '').trim();
  const bearer = /^Bearer\s+(.+)$/i.test(auth) ? auth.replace(/^Bearer\s+/i, '').trim() : '';
  const supplied = q || bearer || '';
  if (!constantTimeEq(supplied, expected)){
    return json(401, { error: 'unauthorized' }, CORS);
  }

  const token = env.SUBSCRIBER_GITHUB_TOKEN;
  if (!token) return json(500, { error: 'store not configured' }, CORS);

  const headers = ghHeaders(token, UA);

  let subscribers = [];
  let applicants  = [];
  let visitsRaw   = { days: {} };
  try {
    const [subs, apps, vis] = await Promise.all([
      readFile('data/subscribers.json', headers),
      readFile('data/applicants.json',  headers),
      readFile('data/visits.json',      headers),
    ]);
    if (Array.isArray(subs)) subscribers = subs;
    if (Array.isArray(apps)) applicants  = apps;
    if (vis && typeof vis === 'object') visitsRaw = vis;
  } catch(e){
    return json(502, { error: 'store read failed', detail: String(e).slice(0, 200) }, CORS);
  }

  return json(200, {
    ok: true,
    updatedAt: new Date().toISOString(),
    subscribers,
    applicants,
    visits: summariseVisits(visitsRaw),
  }, CORS);
}

export async function onRequest(){
  return json(405, { error: 'GET only' }, CORS);
}
