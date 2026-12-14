# Migrating from Vercel to Cloudflare

This repo is ready to deploy on Cloudflare Pages. The Vercel setup is
intentionally left in place so you can roll back if anything goes wrong.
Nothing changes for visitors during the cutover; both hosts can serve the
same commits in parallel while DNS settles.

## What is already done in code

- Three endpoints ported to Cloudflare Pages Functions at
  `functions/api/subscribe.js`, `functions/api/track.js`,
  `functions/api/admin-data.js`. Same behaviour as before: writes land in
  `data/subscribers.json` and `data/visits.json` in this repo via the GitHub
  Contents API, read by the admin dashboard at `/admin`.
- `_headers` mirrors the headers block from `vercel.json`
  (asset caching, HTML no-store, security headers, sitemap and robots types).
- `_redirects` mirrors the redirects block (applied-research, strata-app and
  friends).
- `wrangler.toml` pins the build command, output directory and compatibility
  date for local `wrangler pages dev` if you ever want to run it.
- `content/privacy.md` and `content/cookies.md` now say Cloudflare instead
  of Vercel.
- The Vercel files (`vercel.json`, `api/*.js`) are untouched so a push to
  this branch keeps working on both hosts until you delete them.

## Supabase

You mentioned moving away from Supabase; the only reference anywhere in the
repo is an empty placeholder in `assets/strata/data/config.json` left for
a future optional auth integration. Supabase has never been used, so there
is nothing to migrate.

## The simple steps left for you

### 1. Create the Cloudflare Pages project

In the Cloudflare dashboard → Workers &amp; Pages → Create → Pages → Connect to
Git.

- GitHub repository: `marcelkempers96/transitions-lab`
- Production branch: `main`
- Build command: `python3 _build.py`
- Build output directory: `/` (the repo root)
- Environment variables (Production and Preview both):
    - `SUBSCRIBER_GITHUB_TOKEN` = the same fine-grained PAT you use on
      Vercel today (Contents: Read/Write on this repo)
    - `ADMIN_KEY` = the same long random string you use on Vercel today

Click Save and Deploy. First build takes a couple of minutes. The Pages
project gets a URL like `transitions-lab.pages.dev`; visit `/admin` there
to confirm the dashboard loads and shows real data.

### 2. Point the domain

Still inside the Cloudflare Pages project: Custom Domains → Set up a custom
domain → `transitionslab.org` (and `www.transitionslab.org` if you use that
too).

Cloudflare will either add the DNS records for you (if the domain is already
on Cloudflare DNS) or tell you the two nameservers to set at your current
registrar (Vercel, Namecheap, GoDaddy, whichever one you use). If it is the
second case, log in to that registrar and change the nameservers to the two
Cloudflare gives you. Propagation is usually fast but can take up to 24
hours. The SSL certificate is issued automatically.

### 3. (Optional) Transfer the registration to Cloudflare

Cheapest renewals, free WHOIS privacy. Cloudflare Dashboard → Registrar →
Transfer Domains. You will need the auth code from your current registrar.
This step is optional; pointing nameservers alone is enough to run the site
on Cloudflare.

### 4. (Optional) Turn on Cloudflare Web Analytics

Cloudflare Dashboard → Analytics &amp; Logs → Web Analytics → Add a site →
`transitionslab.org`. Copy the beacon snippet it gives you and paste it into
`assets/site.js` or into the `base.html` shell in `_build.py` (I can wire it
if you paste the token here). Note: the Lab's own `/api/track` tracker keeps
working independently, so the `/admin` dashboard numbers do not depend on
Cloudflare Web Analytics.

### 5. Verify, then retire Vercel

Once the site is serving from Cloudflare and the admin dashboard shows
recent hits:

- Submit the newsletter form on `transitionslab.org/strata` with a throwaway
  email and confirm a commit lands in `data/subscribers.json`.
- Load three or four pages and confirm their paths appear in the next
  `/admin` refresh.
- Only then: go to the Vercel dashboard, open the project, and either
  disconnect it from Git or delete it.
- After Vercel is gone you can safely remove `vercel.json` and the `api/`
  folder from this repo in a single commit. Leave them until then: they are
  the rollback path.

## Risk notes

**Shared data layer.** Both hosts write to the same `data/*.json` files.
If both are live at once (during the few minutes between the Cloudflare
cutover and the Vercel disconnect), two writes could race. GitHub returns
409 on a sha conflict and the retry loop handles it, so you get at worst a
single lost view count. Signups write with an email-uniqueness check, so a
race there resolves cleanly too.

**Country header changes.** Vercel sent country as `X-Vercel-IP-Country`;
Cloudflare sends it as `CF-IPCountry`. The port reads the new one. Hits
before the cutover remain correctly tagged (data was already written), only
new hits use the new source.

**GitHub-as-database is still the bottleneck.** This is unchanged from
Vercel: every page view is a commit against this repo. It is fine at
current traffic; if the site gets very busy, the natural upgrade path is
Cloudflare KV (free tier is generous, writes are milliseconds, no commit
churn). I can wire that whenever you want to; it is a separate change.
