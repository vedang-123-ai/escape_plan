"""A window above ground level is a second way out, never the first while stairs exist.

The App Store audit (2027-01-01) found four Starter House upstairs rooms whose MAIN
route was a second-storey window: the flat 12 m window penalty lost to any stairs
route more than ~12 m longer. UPPER_FLOOR_WINDOW_PENALTY applies to the primary search
only, so the window stays the backup.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

from app import config
from app.main import app

FIXTURES = Path(__file__).resolve().parents[2] / "schema" / "fixtures"


@pytest.fixture
def client(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("BACKEND_BEARER_TOKEN", "upper-floor-token")
    config.get_settings.cache_clear()
    yield TestClient(app, headers={"Authorization": "Bearer upper-floor-token"})
    config.get_settings.cache_clear()


def _plan(client: TestClient, name: str, **extra) -> dict[str, dict]:
    home = json.loads((FIXTURES / f"{name}.json").read_text())
    resp = client.post("/routes", json={"home": home, **extra})
    assert resp.status_code == 200, resp.text
    upstairs = {f["id"] for f in home["floors"] if f["level"] > 0}
    return {r["room_name"]: r for r in resp.json()["rooms"] if r["floor_id"] in upstairs}


@pytest.mark.parametrize("name", ["starter-house", "twostory", "jagged"])
def test_no_upstairs_room_escapes_first_through_a_window(client: TestClient, name: str):
    for room, plan in _plan(client, name).items():
        assert plan["primary"] is not None, room
        assert not plan["primary"]["uses_window"], f"{room}: main route is an upstairs window"


def test_the_upstairs_window_stays_the_backup(client: TestClient):
    rooms = _plan(client, "starter-house")
    for room in ("Primary Bedroom", "Bedroom 2", "Bedroom 3"):
        assert rooms[room]["secondary"]["uses_window"], room


def test_someone_who_cannot_use_stairs_still_gets_the_window(client: TestClient):
    rooms = _plan(client, "starter-house", constraints={"avoid_stairs": True})
    assert rooms["Primary Bedroom"]["primary"]["uses_window"]
