"""A route's path never names another host: the key goes to the API's own address only."""

import httpx
import pytest

from widar import Widar

KEY = "wd_test_" + "0123456789abcdef" * 4


def client():
    seen = []

    def answer(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(200, json={"object": "list", "data": []})

    k = Widar(KEY, base_url="https://api.widar.com", max_retries=0, http_client=httpx.Client(transport=httpx.MockTransport(answer)))
    return k, seen


@pytest.mark.parametrize("template, path", [
    ("@evil.example/x", ()),
    ("//evil.example/x", ()),
    ("evil.example/x", ()),
    ("/\\evil.example/x", ()),
    ("{id}/x", ("@evil.example",)),
])
def test_a_path_that_names_another_host_is_refused(template, path):
    k, seen = client()
    with pytest.raises(ValueError):
        k.request_path("GET", template, path)
    assert seen == []


def test_the_api_own_path_carries_the_key():
    k, seen = client()
    k.request_path("GET", "/v1/members/{member}", ("a@b.example",), {"limit": 5})
    assert len(seen) == 1
    assert seen[0].url.host == "api.widar.com"
    assert seen[0].url.raw_path == b"/v1/members/a%40b.example?limit=5"
    assert seen[0].headers["authorization"] == "Bearer " + KEY
