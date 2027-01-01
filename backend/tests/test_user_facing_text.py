"""No HomeModel id reaches text a person reads.

The App Store audit (2027-01-01) found ids on the screens a reviewer sees first: the
default home's largest deduction read "Move sofa 'o_1_sofa_living' away from heat
source", and every room of Apartment 4B said "every route depends on exit 'd_entry'",
which the printed plan then repeated. Titles and details name things by kind and room.

This walks every bundled fixture, all three perils, and fails on any room, opening,
object or stair id found in a checklist title or detail, a score component label or
detail, or a route finding.
"""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from fastapi.testclient import TestClient

from app import config
from app.main import app
from app.models import HomeModel

FIXTURES = Path(__file__).resolve().parents[2] / "schema" / "fixtures"
HOMES = sorted(p.stem for p in FIXTURES.glob("*.json"))


def _ids(home: HomeModel) -> set[str]:
    ids: set[str] = set()
    for floor in home.floors:
        ids.update(r.id for r in floor.rooms)
        ids.update(o.id for o in floor.openings)
        ids.update(o.id for o in floor.objects)
    ids.update(s.id for s in home.stairs)
    # A one- or two-letter id ("r1") would match inside ordinary words.
    return {i for i in ids if len(i) >= 3}


def _leaks(text: str, ids: set[str]) -> list[str]:
    return [i for i in ids if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", text)]


def _load(name: str) -> tuple[dict, HomeModel]:
    raw = json.loads((FIXTURES / f"{name}.json").read_text())
    return raw, HomeModel.model_validate(raw)


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch):
    """The real endpoints, exactly as the app calls them."""
    monkeypatch.setenv("BACKEND_BEARER_TOKEN", "user-facing-text-token")
    config.get_settings.cache_clear()
    yield TestClient(app, headers={"Authorization": "Bearer user-facing-text-token"})
    config.get_settings.cache_clear()


@pytest.mark.parametrize("name", HOMES)
def test_checklist_and_score_text_name_no_ids(name: str, client: TestClient):
    raw, home = _load(name)
    ids = _ids(home)
    resp = client.post("/score", json={"home": raw})
    assert resp.status_code == 200, resp.text
    breakdown = resp.json()
    problems = []
    for item in breakdown["checklist"]:
        for text in (item["title"], item["detail"]):
            if leaked := _leaks(text, ids):
                problems.append(f"{item['id']}: {leaked} in {text!r}")
    for comp in breakdown["components"]:
        for text in (comp["label"], comp.get("detail") or ""):
            if leaked := _leaks(text, ids):
                problems.append(f"{comp['key']}: {leaked} in {text!r}")
    assert not problems, "\n".join(problems)


@pytest.mark.parametrize("name", HOMES)
@pytest.mark.parametrize("peril", ["fire", "earthquake", "tornado"])
def test_route_findings_name_no_ids(name: str, peril: str, client: TestClient):
    raw, home = _load(name)
    ids = _ids(home)
    resp = client.post("/routes", json={"home": raw, "peril": peril})
    assert resp.status_code == 200, resp.text
    problems = [
        f"{room['room_name']}/{f['kind']}: {leaked} in {f['detail']!r}"
        for room in resp.json()["rooms"]
        for f in room["findings"]
        if (leaked := _leaks(f["detail"], ids))
    ]
    assert not problems, "\n".join(problems)
