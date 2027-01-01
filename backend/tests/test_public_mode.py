"""Public mode: `REQUIRE_BEARER_TOKEN=false`, the App Store configuration.

A shipped app cannot keep a secret, so the App Store build carries no bearer
token (decisions.md, 2027-01-01). Switching the token off must not open anything
that is not rate limited, and must not touch the per-user JWT routes. These tests
hold both halves:

- every token-guarded route also carries a per-IP rate limit, so turning the
  token off can never leave a route open and unlimited;
- with the token off, those routes answer without credentials;
- `/auth/me` and `/homes*` still refuse a request with no JWT.
"""

from __future__ import annotations

import re

import pytest
from fastapi.testclient import TestClient

from app import config, rate_limit
from app.deps import require_token
from app.main import app
from app.rate_limit import ai_rate_limit, compute_rate_limit
from tests.test_route_guards import ALL_API_ROUTES, GUARDED

RATE_LIMITS = {ai_rate_limit, compute_rate_limit}


def _dependencies(route) -> set:
    return {d.dependency for d in route.dependencies}


TOKEN_ROUTES = [
    (path, route) for path, route in ALL_API_ROUTES if require_token in _dependencies(route)
]
JWT_ONLY = [
    (method, path) for method, path in GUARDED if path not in {p for p, _ in TOKEN_ROUTES}
]


@pytest.fixture(autouse=True)
def _public_env(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("BACKEND_BEARER_TOKEN", "public-mode-test-token")
    monkeypatch.setenv("REQUIRE_BEARER_TOKEN", "false")
    monkeypatch.setenv("JWT_SECRET_KEY", "public-mode-test-signing-secret-over-32-bytes")
    config.get_settings.cache_clear()
    rate_limit.limiter.reset()
    rate_limit.budget.reset()
    yield
    config.get_settings.cache_clear()
    rate_limit.limiter.reset()
    rate_limit.budget.reset()


def test_the_token_routes_are_found():
    paths = {path for path, _ in TOKEN_ROUTES}
    for expected in ("/routes", "/score", "/convert", "/diff_obstructions", "/explain", "/chat"):
        assert expected in paths


@pytest.mark.parametrize("path", [p for p, _ in TOKEN_ROUTES])
def test_every_token_route_is_also_rate_limited(path: str):
    route = dict(TOKEN_ROUTES)[path]
    assert _dependencies(route) & RATE_LIMITS, (
        f"{path} is guarded by the token alone. With REQUIRE_BEARER_TOKEN=false it "
        "would be open and unlimited: use COMPUTE_GUARDS or AI_GUARDS."
    )


@pytest.mark.parametrize("path", [p for p, _ in TOKEN_ROUTES])
def test_token_routes_answer_without_credentials(path: str):
    client = TestClient(app, raise_server_exceptions=False)
    resp = client.post(path, json={})
    # An empty body is a validation error (422), which proves the request got
    # past the guard; the point is only that it is not a 401.
    assert resp.status_code != 401, f"{path} still demands the token in public mode"


@pytest.mark.parametrize(("method", "path"), JWT_ONLY, ids=[f"{m} {p}" for m, p in JWT_ONLY])
def test_account_routes_still_need_their_jwt(method: str, path: str):
    client = TestClient(app, raise_server_exceptions=False)
    url = re.sub(r"\{[^}]+\}", "x", path)
    kwargs = {"json": {}} if method in {"POST", "PUT", "PATCH"} else {}
    assert client.request(method, url, **kwargs).status_code == 401


def test_the_token_is_required_by_default(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.delenv("REQUIRE_BEARER_TOKEN")
    config.get_settings.cache_clear()
    assert config.get_settings().require_bearer_token is True


@pytest.mark.parametrize("raw", ["flase", "maybe", "2"])
def test_an_ambiguous_value_refuses_to_start(monkeypatch: pytest.MonkeyPatch, raw: str):
    monkeypatch.setenv("REQUIRE_BEARER_TOKEN", raw)
    config.get_settings.cache_clear()
    with pytest.raises(RuntimeError, match="REQUIRE_BEARER_TOKEN"):
        config.get_settings()
