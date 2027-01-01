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
- Anish: OK to ship "Anish's House" publicly, or rename it?

## Next steps
- Owner: `docs/appstore/RELEASE.md` top to bottom. First real-device run will be the TestFlight build.
