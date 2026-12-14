/*
 * Shared helpers for Cloudflare Pages Functions port of the Lab's API.
 *
 * All three endpoints (subscribe, track, admin-data) store their data as
 * JSON files in this same repo via the GitHub Contents API, same as the
 * Vercel version. Only the runtime shim changes: Node (process.env, Buffer,
 * (req, res)) is replaced with Workers (env, TextEncoder/btoa, Request/Response).
 */

export const REPO   = 'marcelkempers96/transitions-lab';
export const BRANCH = 'main';
export const GH_API = 'https://api.github.com';

// UTF-8 safe base64 encode and decode, since Buffer does not exist in
// the Workers runtime.
export function b64encode(utf8str){
  const bytes = new TextEncoder().encode(utf8str);
  let bin = '';
  for (let i = 0; i < bytes.length; i++) bin += String.fromCharCode(bytes[i]);
  return btoa(bin);
}
export function b64decode(b64str){
  const bin = atob(b64str);
  const bytes = new Uint8Array(bin.length);
  for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
  return new TextDecoder('utf-8').decode(bytes);
}

export function json(status, body, extraHeaders){
  return new Response(JSON.stringify(body), {
    status,
    headers: Object.assign({
      'Content-Type': 'application/json; charset=utf-8',
      'Cache-Control': 'no-store',
    }, extraHeaders || {}),
  });
}

export function noContent(extraHeaders){
  return new Response(null, { status: 204, headers: extraHeaders || {} });
}

// Constant-time string equality for secret comparison.
export function constantTimeEq(a, b){
  if (typeof a !== 'string' || typeof b !== 'string') return false;
  if (a.length !== b.length) return false;
  let out = 0;
  for (let i = 0; i < a.length; i++) out |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return out === 0;
}

export function ghHeaders(token, ua){
  return {
    'Authorization': 'Bearer ' + token,
    'Accept': 'application/vnd.github+json',
    'User-Agent': ua,
    'X-GitHub-Api-Version': '2022-11-28',
  };
}
