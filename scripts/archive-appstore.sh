#!/usr/bin/env bash
#
# archive-appstore.sh — archive a Release build and upload it to App Store Connect.
#
# Before the first run (docs/appstore/RELEASE.md has the full list):
#   * Xcode → Settings → Accounts is signed in to the PAID developer team in
#     scripts/ExportOptions-AppStore.plist (94AD5J95YF, the project's DEVELOPMENT_TEAM);
#   * the app record exists in App Store Connect with this bundle id;
#   * the deployed backend runs with REQUIRE_BEARER_TOKEN=false. A Release build carries
#     no token, so against a token-gated backend every route, score and chat is a 401.
#
# It refuses to upload an archive that bundles BackendConfig.local.json: that file holds
# the shared bearer token and must never leave a developer's machine (A14-02).
#
# Usage:   scripts/archive-appstore.sh [build-number]   (default: UTC yyyymmddHHMM)
#          EXPORT_ONLY=1 scripts/archive-appstore.sh    (export an .ipa locally, no upload)
# The build number must go up with every upload; the timestamp default always does.
# Output: .build/appstore/ (gitignored). Exit 0 = archived and uploaded (or exported).

set -euo pipefail
cd "$(dirname "$0")/.."

BUILD_NUMBER="${1:-$(date -u +%Y%m%d%H%M)}"
OUT=".build/appstore"
ARCHIVE="$OUT/escape_plan-$BUILD_NUMBER.xcarchive"
OPTIONS="scripts/ExportOptions-AppStore.plist"
mkdir -p "$OUT" .build/logs

if [[ -n "${EXPORT_ONLY:-}" ]]; then
  OPTIONS="$OUT/ExportOptions-export.plist"
  cp scripts/ExportOptions-AppStore.plist "$OPTIONS"
  /usr/libexec/PlistBuddy -c "Set :destination export" "$OPTIONS"
fi

echo "Archiving Release, build $BUILD_NUMBER…"
xcodebuild archive \
  -project escape_plan.xcodeproj -scheme escape_plan -configuration Release \
  -destination 'generic/platform=iOS' -archivePath "$ARCHIVE" \
  -allowProvisioningUpdates CURRENT_PROJECT_VERSION="$BUILD_NUMBER" \
  > ".build/logs/archive-$BUILD_NUMBER.log" 2>&1 \
  || { echo "archive failed — see .build/logs/archive-$BUILD_NUMBER.log"; exit 1; }

APP="$(find "$ARCHIVE/Products/Applications" -maxdepth 1 -name '*.app' | head -1)"
if [[ -e "$APP/BackendConfig.local.json" ]]; then
  echo "REFUSING: the archive bundles BackendConfig.local.json (the shared token)."
  exit 1
fi
echo "ok  no bundled token in $(basename "$APP")"

echo "Exporting$([[ -z "${EXPORT_ONLY:-}" ]] && echo ' and uploading')…"
xcodebuild -exportArchive -archivePath "$ARCHIVE" -exportOptionsPlist "$OPTIONS" \
  -exportPath "$OUT/export-$BUILD_NUMBER" -allowProvisioningUpdates \
  > ".build/logs/export-$BUILD_NUMBER.log" 2>&1 \
  || { echo "export failed — see .build/logs/export-$BUILD_NUMBER.log"; exit 1; }

echo "done  build $BUILD_NUMBER. It appears in App Store Connect → TestFlight after processing (~15 min)."
