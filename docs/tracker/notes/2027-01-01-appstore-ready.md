# appstore-ready — make the app App Store ready

- **Who:** P3 (vedang), with Claude
- **Date(s):** 2027-01-01
- **Status when I stopped:** code and docs done on `appstore-ready`; every remaining step needs the owner's Apple
  account, Render dashboard or an iPhone (`docs/appstore/RELEASE.md`, BLOCKERS "App Store readiness").

## What happened
- Found the real blocker: a Release build carries no bearer token (Debug-only copy phase plus a membership
  exception), so the App Store app would get 401 from `/routes`, `/score` and `/chat`. It does not show "not
  configured": `APIClient` sent an empty `Bearer ` header.
- Backend: `REQUIRE_BEARER_TOKEN` (default true; render.yaml sets false). `/convert` and `/diff_obstructions` were
  token-only with no rate limit, so they moved to `COMPUTE_GUARDS`. `tests/test_public_mode.py` (28 tests) fails any
  token route without a rate limit; mutation-checked against the old `main.py` (2 failures, the two routes fixed).
- iOS: no Authorization header without a token; iPhone-only; privacy manifest declares Import Plan photos.
- Docs: `docs/appstore/` (privacy policy, listing with review notes and privacy-label answers, release steps);
  `scripts/check-appstore-listing.py`, `scripts/archive-appstore.sh`, `scripts/ExportOptions-AppStore.plist`.

## Decisions / surprises
- Kept IP (from `CF-Connecting-IP`) as the rate-limit key instead of adding a client-sent device id: the caller sets a
  device id, which is the weakness `rate_limit.py` was written to remove (S11.27).
- App Attest deferred: it would make routes depend on an attestation check and does not bound spend.
- The bearer token was printed in this session while reading config; BLOCKERS asks for a rotation.

## Questions for teammates
- None. (The Anish's House question was settled by renaming it to Starter House.)

## Next steps
- Owner: `docs/appstore/RELEASE.md` top to bottom. First real-device run will be the TestFlight build.

## Part 2: Starter House and the review audit (same day)
- "Anish's House" is now "Starter House" (fixture file, enum case, display name, assistant copy, README). Its
  seed-once key stays `anishs-house`, so a phone that already has it never gets a second factory copy.
- Whole-app audit for App Review: 26 findings logged under BLOCKERS "App Store review audit". The ones most likely
  to fail review: icon alpha channel (B1), no permission prompt before sending to Anthropic (B2, Guideline 5.1.2(i)),
  Render cold start 122.6 s vs a 90 s app timeout (B3). The most visible: raw ids in task titles, findings, sources and
  the PDF (H2-H4), the assistant leaking its citation retry and contradicting the engine on exits (H5, H6).
- Spent: one live `/explain` (preflight) and two live `/chat` calls.
- Nothing from the audit was fixed; owner asked for a report first.

## Part 3: fixing the audit (same day)
- Fixed in code: icon alpha (B1), Anthropic permission sheet (B2), display name (H1), ids in tasks/findings/PDF
  (H2, H3), source names (H4), chat retry leak (H5), chat grounded in the engine (H6), canned fallback removed (H8),
  upstairs windows no longer main routes (H9), Sample badge (H10), shutoffs per home (M1), dresser category (M3),
  one no-cover task (M4), named safe room (M5), plain errors (M7), spelling (L1), jargon (L2), compute timeout 150 s.
- Left for the owner: Render plan (B3), live re-test of the review question (H7), the egress-severity scoring call
  (M2, measured: Apartment 70 → 40, nine tests), icon colour (L3), and everything that needs a simulator or device
  (U1-U5). Full list with how each fix was checked: BLOCKERS "App Store review audit".
- Surprise: chat and import timeouts are paired with server deadlines by `test_ai_deadlines.py`; raising them broke
  that pairing, so only the compute timeout went up.
- Surprise: `docs/route-samples/` were already stale against the engine; left alone (U5).
