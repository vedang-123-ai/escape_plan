"""The app bundles a copy of sources.json to show source NAMES instead of ids.

`escape_plan/Readiness/SourceCatalog.swift` reads `escape_plan/Resources/sources.json`.
If the copy drifts from the corpus original, the app could name a source the corpus no
longer has, or show a raw id for a new one (App Store audit, 2027-01-01).
"""

from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def test_bundled_sources_copy_is_byte_identical():
    original = (REPO / "backend" / "corpus" / "sources.json").read_bytes()
    bundled = (REPO / "escape_plan" / "Resources" / "sources.json").read_bytes()
    assert bundled == original, (
        "escape_plan/Resources/sources.json differs from backend/corpus/sources.json: "
        "cp backend/corpus/sources.json escape_plan/Resources/sources.json"
    )
