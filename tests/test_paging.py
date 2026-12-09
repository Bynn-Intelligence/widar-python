"""auto_paging_iter follows next_cursor to the last page, and stops."""

import httpx
import pytest

from widar import Widar


def client(pages):
    seen = []

    def answer(request: httpx.Request) -> httpx.Response:
        cursor = request.url.params.get("cursor")
        seen.append(cursor)
        return httpx.Response(200, json=pages[cursor])

    k = Widar("wd_test_x", base_url="https://api.widar.com", http_client=httpx.Client(transport=httpx.MockTransport(answer)))
    return k, seen


def test_every_item_of_every_page_in_order():
    k, seen = client(
        {
            None: {"object": "list", "items": [{"id": "mrk_3"}, {"id": "mrk_2"}], "has_more": True, "next_cursor": "mrk_2"},
            "mrk_2": {"object": "list", "items": [{"id": "mrk_1"}], "has_more": False, "next_cursor": None},
        }
    )
    ids = [r["id"] for r in k.auto_paging_iter(k.mark_records.list, params={"limit": 2})]
    assert ids == ["mrk_3", "mrk_2", "mrk_1"]
    assert seen == [None, "mrk_2"]


def test_a_cursor_given_back_stops_it():
    k, _ = client({None: {"object": "list", "items": [], "has_more": True, "next_cursor": "mrk_9"}, "mrk_9": {"object": "list", "items": [], "has_more": True, "next_cursor": "mrk_9"}})
    with pytest.raises(RuntimeError, match="gave back the cursor"):
        list(k.auto_paging_iter(k.mark_records.list))


def test_the_page_cap_stops_it_with_the_cursor_to_resume():
    k, _ = client({None: {"object": "list", "items": [{"id": "a"}], "has_more": True, "next_cursor": "c1"}, "c1": {"object": "list", "items": [{"id": "b"}], "has_more": True, "next_cursor": "c2"}})
    with pytest.raises(RuntimeError, match="cursor=c2"):
        list(k.auto_paging_iter(k.mark_records.list, max_pages=2))
