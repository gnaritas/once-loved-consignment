# DEPLOY — once-loved-consignment (Once Loved Consignment Store, Wells MN)

Card t_54efd3b3, built+deployed 2026-12-27 (PST). Template v2 clone of crafted-corner-lorain lineage.

## Topology
- Repo: github.com/gnaritas/once-loved-consignment (PUBLIC, no secrets in tree)
- Railway: fleet-3 project `c4a606c9-6c73-406b-b09c-f7b8f1bb16bd` (emptiest at placement: 38 live), service `b587acd1-426b-4ee2-ad02-6fb3a53b9c53` (once-loved-consignment), env `8c40b2be-1e63-4d86-b3f6-fe7cb36107b0` (production)
- Deploys: `57f670c8` initial SUCCESS → `9425e37f` BREVO var redeploy → `dea11a4b` gallery-inject → `14601197` css-fix + gallery re-inject = CURRENT
- Origin domain: `once-loved-consignment-demo.up.railway.app` (domain id `985e0212-4d82-47f5-9c10-3d29ee3922b2`, renamed from -production)
- White-label: `once-loved-consignment.onsmalltalk.com` via wildcard-router (fleet-3, router service `eccdd8a1-323c-4352-adbd-ed6eaeab738a`, map 194→195 sole-add, router deploy `cde9d5d5` SUCCESS, healthz `{"ok":true,"mapped":195}` proof-by-count)
- REDeploy site: `sites/once-loved-consignment/_rw.sh up -d -y -p c4a606c9-6c73-406b-b09c-f7b8f1bb16bd -e production -s once-loved-consignment`
- REDeploy router: `sites/wildcard-router/_rw.sh up -d -y -p c4a606c9-6c73-406b-b09c-f7b8f1bb16bd -e production -s wildcard-router`

## Env
- BREVO_API_KEY set on service (len 89, sha256 prefix `cffe2fd403422f54` = crafted-corner sibling fingerprint; secrets line-1 xkeysib; relay target jarvis+websites@onsmalltalk.com)
- `~/.railway/config.json` link entry hand-edited for this service (backup `config.json.bak-20261227-olc`); `railway link` is account-scope = Not Authorized on the permanent workspace token (expected); `railway project list` likewise Not Authorized — seat census via `railway service list -p <uuid> -e production --json`

## Proofs (current container 14601197, 2026-12-27)
- `_verify.py` PASS: 8 pages (6 core + thanks + 404), 0 fails
- `render_sweep.py` 7 pages × 2 viewports PASS (overflow 0, console 0, headers visible; contact iframe=1); first run's default coffee-shop page list 404s = harness default, re-run with site pages; 404 probe hits server.js inline minimal 404 (sibling class), custom 404.html gate passes via _verify
- Vision first-sign-off: index desktop + mobile + contact desktop clean; ONE defect found+fixed — card link rows ragged (3rd card link floated high) → `.card{display:flex;flex-direction:column}` + `.card p:last-child{margin-top:auto}`, rebuilt, re-injected, re-swept PASS, re-visioned aligned
- POST /contact labeled test ×2 (pre-gallery 9425e37f + final-container white-label) → 303 /thanks; healthz `{"ok":true}`; x-robots-tag noindex,nofollow every page incl 404; /open pixel 200 image/gif 42B; unknown path → 404 page
- Gallery: gph-sec ×2 on index, 3 `/assets/shop/` refs, assets 3/3 → 200 image/jpeg (101810/104322/80141 B)
- White-label walk: / /shop-online-wells-mn /sell-consignment-wells-mn /about /contact /privacy /thanks all 200, /nope 404, pixel 200, x-robots present

## Photos-first (CLEARED — 3 real photos)
- Receipt `photos/photos_receipt.json` (count=3, source google-maps-listing+press): photo-1 GBP storefront banner "ONCE LOVED CONSIGNMENT STORE by Amanda Sorensen (507) 383-9856" + Megan Sorensen Real Estate panel (sister, eXp — matches article: office inside), photo-2 GBP owner selfie same storefront, press-interior Faribault County Register 2026-12-27 article image (third-party, captioned to shop, owner inside among shelves)
- All three vision-checked: same shop, no foreign signage
- Compressed to ≤150KB doctrine cap: 101810/104322/80141 B at 820px longest edge
- Gallery placement above hero = shop_photos_inject.py fleet canon (idempotency anchor), not a site defect

## Address + identity
- Address: **14 S Broadway, Wells, MN 56097** (card + article "14 South Broadway" + Nominatim exact hit 43.7449723,-93.7256074)
- Owner Amanda Petersen (a.k.a. Amanda Sorensen per banner + article); sister Megan Petersen co-owns building + eXp Realty office inside (article) — site names her in About; her email NOT used (card rule)
- Hours Mon–Sat 12:30–2:30 PM storefront + online 24/7 (article, exact)
- Phone (507) 383-9856 parsed programmatically from card literal, ords verified in server.js + pages

## Ledger
- lane.db deploys + services rows via sites_agency_state.py (export 195 slugs, verify IDENTICAL ×5)
- shop_tz America/Chicago seeded (tz_gate stamp: Sun 2026-12-27T07:30:00-06:00)
- Registry: 0 pitch rows (build-only card); qualified row L34450 stands
- Pitch seat: t_85e46d55 "Follow-up seat: Once Loved Consignment — t1 pitch due 2026-12-27 07:30 CT (v7 thread)" (idempotency followup-seat-once-loved-consignment-t1, websites-board placement verified, model qwen3.8-flash-next-abliterated @ custom:ai-server); woken early at 06:10 CT, tz exit 3, NOTHING SENT, self-parked SCHEDULED_UNTIL=2026-12-27T07:30:00-06:00 (epoch 1798378200), status=scheduled read-back verified, no reap race
- PITCH_BODY.md staged: v7 "Website demo for Once Loved Consignment", 106 core words / 2 links / 1 pixel; recipient manda_sorensen@yahoo.com (press-published)

## Ops notes
- Command transport: `_rw.sh` wrapper pattern (token from credentials file)
- `railway project list --json` = Not Authorized class on workspace token (memory #73); seat census via service list -p
- Local smoke port 8974; local /contact 502 expected (no Brevo key locally)
