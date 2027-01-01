# Releasing Escape Plan on the App Store

The code side is done on branch `appstore-ready` (decisions.md, 2027-01-01). What is left needs a person with the
Apple account, a credit card or an iPhone. Do it in this order; each step unblocks the next.

## 1. Accounts and money (owner)

- [ ] **Apple Developer Program**, $99/year: <https://developer.apple.com/programs/enroll/>. You must be 18 or older
  to enroll, so a parent or guardian may need to enroll and add you to the team. The name on the account is the
  seller name shown on the App Store.
- [ ] Confirm the team is **94AD5J95YF** (the project's `DEVELOPMENT_TEAM`). If the paid team has a different id,
  change it in Xcode → target escape_plan → Signing & Capabilities, and in `scripts/ExportOptions-AppStore.plist`.
- [ ] **Anthropic Console → Limits: set a monthly spend limit.** The server caps AI calls per day, but this is the
  only hard ceiling on the bill.
- [ ] **Render: move `escape-plan-backend` off the free plan**, at least while Apple is reviewing. A free service
  sleeps, and the first request after a sleep can take about a minute; a reviewer who sees no routes may reject
  the app as broken.

## 2. Server (owner, Render dashboard)

- [ ] Merge `appstore-ready` to `main`, which deploys. Check that `REQUIRE_BEARER_TOKEN` is `false` in the service's
  Environment tab. If the service was not created from the blueprint, add it there by hand.
- [ ] Rotate `BACKEND_BEARER_TOKEN` (Environment → regenerate) and put the new value in
  `escape_plan/BackendConfig.local.json` on each developer Mac. Debug builds still send it.
- [ ] Check that routes work with no token:
  `curl -s -X POST https://escape-plan-backend.onrender.com/routes -H 'Content-Type: application/json' -d '{}'`
  should answer **422** (the empty body is rejected), not **401**.

## 3. App Store Connect record (owner)

- [ ] <https://appstoreconnect.apple.com> → Apps → **+ New App**: iOS, name from `listing.md`, language English (U.S.),
  bundle id **`cac.Escape-Plan`** (register it first under Certificates, Identifiers & Profiles if it is not
  listed), SKU e.g. `escapeplan-ios-1`.
- [ ] Pricing and Availability: Free. Under **iPhone and iPad Apps on Apple Silicon Mac**, turn availability **off**
  (RoomPlan and the camera flow are built for iPhone).
- [ ] Fill the three blanks in `docs/appstore/privacy-policy.md` (date, developer name, contact email), merge, then
  paste its URL into App Privacy.
- [ ] Paste every field from `docs/appstore/listing.md` (run `python3 scripts/check-appstore-listing.py` after any
  edit). Answer App Privacy and the age-rating questionnaire as that file says.

## 4. Build and TestFlight (owner, on a Mac that can archive)

- [ ] Xcode → Settings → Accounts: sign in with the paid Apple ID.
- [ ] `scripts/archive-appstore.sh`. It archives Release, refuses an archive that contains the token file, and
  uploads. Or in Xcode: Product → Archive → Distribute App → App Store Connect.
- [ ] When the build has processed (about 15 minutes), install it on a real iPhone through **TestFlight** and walk
  the review notes path: score, routes on the sample home, a fire simulation, Tasks, one assistant question. This
  is the first time the app will have run on a device (BLOCKERS), so budget time for fixes.
- [ ] Take the screenshots listed at the end of `listing.md` from that build.

## 5. Submit

- [ ] App Store Connect → the 1.0 version → pick the build → **Add for Review** → Submit.
- [ ] Review usually takes a day or two. If it is rejected, the message names a guideline; fix that and resubmit
  with a higher build number (the archive script's default is a timestamp, so it always goes up).

## Decisions left to the owner

- **`Anish's House`** ships as a starter home. It is a real, named person's floor plan (no address, no household
  names). Before a public release, get Anish's OK or rename it to a generic sample.
