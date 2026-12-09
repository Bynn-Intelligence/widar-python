"""The hand-written core: configuration, the request, retries, errors, files and uploads."""

from __future__ import annotations

import base64
import email.utils
import hashlib
import json
import mimetypes
import os
import random
import re
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Iterator, Mapping, Optional
from urllib.parse import quote, urlsplit

import httpx

from ._errors import (
    APIConnectionError,
    APITimeoutError,
    WidarError,
    error_from_response,
)
from ._version import VERSION

DEFAULT_BASE_URL = "https://api.widar.com"
DEFAULT_TIMEOUT = 60.0
DEFAULT_MAX_RETRIES = 2
MAX_WAIT = 60.0
LOOPBACK = {"localhost", "127.0.0.1", "::1"}
CONTENT_TYPES = {
    ".pdf": "application/pdf",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".gif": "image/gif",
    ".webp": "image/webp",
    ".avif": "image/avif",
    ".heic": "image/heic",
    ".heif": "image/heif",
    ".tif": "image/tiff",
    ".tiff": "image/tiff",
    ".mp3": "audio/mpeg",
    ".m4a": "audio/mp4",
    ".wav": "audio/wav",
    ".flac": "audio/flac",
    ".ogg": "audio/ogg",
    ".mp4": "video/mp4",
    ".mov": "video/quicktime",
    ".webm": "video/webm",
    ".txt": "text/plain",
    ".md": "text/markdown",
    ".c2pa": "application/c2pa",
    ".dng": "image/x-adobe-dng",
    ".jxl": "image/jxl",
    ".svg": "image/svg+xml",
    ".aac": "audio/aac",
    ".opus": "audio/opus",
    ".avi": "video/x-msvideo",
    ".markdown": "text/markdown",
    ".epub": "application/epub+zip",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".pptx": "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ".odt": "application/vnd.oasis.opendocument.text",
    ".ods": "application/vnd.oasis.opendocument.spreadsheet",
    ".odp": "application/vnd.oasis.opendocument.presentation",
    ".odg": "application/vnd.oasis.opendocument.graphics",
    ".oxps": "application/oxps",
}


@dataclass
class Download:
    """A file the API answered with: its bytes, type and name."""

    data: bytes
    content_type: str
    file_name: Optional[str]
    # The answer's headers: a marked file's ids (widar-mark-id,
    # widar-manifest-id, widar-timestamp-id) among them.
    headers: dict = field(default_factory=dict)

    def save(self, path: str | os.PathLike) -> Path:
        p = Path(path)
        p.write_bytes(self.data)
        return p


# What stands in for an address that cannot be read, so cannot be cut.
WITHHELD = "[address withheld]"
# An address's scheme, authority and path, at its start.
_ADDRESS = re.compile(r"([A-Za-z][A-Za-z0-9+.-]*)://([^/?#]*)([^?#]*)")
# A character no address holds: a space or a control character, a quote, a
# backslash (an escape in quoted text), and the others RFC 3986 leaves out.
_UNREADABLE = re.compile(r'[\x00-\x20\x7f"<>\\^`{|}]')
_USERINFO = re.compile(r"[A-Za-z0-9._~%!$&'()*+,;=:-]*")
_HOST = re.compile(r"(?:\[[A-Za-z0-9:._~%-]*\]|[A-Za-z0-9._~%!$&'()*+,;=-]*)(?::[0-9]*)?")
_PATH = re.compile(r"[A-Za-z0-9._~%!$&'()*+,;=:@/-]*")
# An address in an error's text: one already withheld; one in double quotes,
# read whole, escapes and all; one with a user, read to its last @ before its
# path, spaces and all; or one written as it is, up to a space, a quote or an
# angle bracket.
_URL_IN_TEXT = re.compile(
    r"[A-Za-z][A-Za-z0-9+.-]*://\[address withheld\]"
    r'|"[A-Za-z][A-Za-z0-9+.-]*://(?:[^"\\]|\\.)*"'
    r"""|[A-Za-z][A-Za-z0-9+.-]*://[^/?#"'<>\r\n]*@[^\s"'<>]*"""
    r"""|[A-Za-z][A-Za-z0-9+.-]*://[^\s"'<>]*"""
)


def redact_url(raw: str) -> str:
    """One address cut to its scheme, host and path: never its user, query
    or fragment. An address that does not read as one (a space, a control
    character or a second @ in it, a host or path no address has) is withheld
    but for its scheme, since what in it is a user or a query cannot be told."""
    m = _ADDRESS.match(raw)
    if not m:
        return WITHHELD
    scheme, authority, path = m.groups()
    cut = f"{scheme}://{WITHHELD}"
    if _UNREADABLE.search(raw):
        return cut
    if "@" in authority:
        userinfo, _, authority = authority.rpartition("@")
        if not _USERINFO.fullmatch(userinfo):
            return cut
    if not _HOST.fullmatch(authority) or not _PATH.fullmatch(path):
        return cut
    return f"{scheme}://{authority}{path}"


def redact_urls(text: str) -> str:
    """`text` with every address in it cut as `redact_url` cuts it: a signed
    address's query (its signature), fragment and user never reach an error."""

    def one(m: re.Match) -> str:
        found = m.group(0)
        return f'"{redact_url(found[1:-1])}"' if found.startswith('"') else redact_url(found)

    return _URL_IN_TEXT.sub(one, text)


def check_base_url(url: str) -> str:
    try:
        parts = urlsplit(url)
    except ValueError:
        raise ValueError(f"base_url is not an address: {redact_url(url)!r}") from None
    if parts.scheme == "https" and parts.hostname:
        return url.rstrip("/")
    if parts.scheme == "http" and parts.hostname in LOOPBACK:
        return url.rstrip("/")
    raise ValueError(f"base_url must be https (http only on this machine), got {redact_url(url)!r}")


def route_url(base_url: str, url_path: str) -> str:
    """The address of a path of the API: the base address with the path after
    its own. A path is refused unless it starts with exactly one "/" and holds
    no backslash: "@host/x", "//host/x" or a backslash after the base would
    name another host, and the key would go there. The address keeps the
    base's scheme and host, or is refused too."""
    if not url_path.startswith("/") or url_path.startswith("//") or "\\" in url_path:
        raise ValueError(f"{url_path!r} is not a path of the API: a path starts with one /")
    url = base_url + url_path
    base, full = urlsplit(base_url), urlsplit(url)
    if (full.scheme, full.netloc) != (base.scheme, base.netloc):
        raise ValueError(f"{url_path!r} leaves the API's address")
    return url


def query_value(v: Any) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (list, tuple)):
        return ",".join(query_value(x) for x in v)
    if isinstance(v, (dict,)):
        return json.dumps(v, separators=(",", ":"))
    return str(v)


def file_name_of(disposition: Optional[str]) -> Optional[str]:
    """The file name of a Content-Disposition as RFC 6266 writes it: its
    filename* (UTF-8, percent-encoded) first, else its filename, a quoted
    string whose ';' and '=' are part of the name."""
    if not disposition:
        return None
    from email.message import Message
    from urllib.parse import unquote

    m = Message()
    m["content-disposition"] = disposition
    plain: Optional[str] = None
    for key, value in m.get_params(header="content-disposition") or []:
        if key != "filename":
            continue
        if isinstance(value, tuple):
            # filename*: (charset, language, the raw percent-decoded bytes as latin-1)
            charset = value[0] or "utf-8"
            return unquote(value[2].encode("latin-1").decode(charset, "replace"))
        plain = plain or value
    return plain or None


def wait_of(response: Optional[httpx.Response], attempt: int) -> float:
    if response is not None:
        ms = response.headers.get("retry-after-ms")
        if ms:
            try:
                return min(max(float(ms) / 1000.0, 0.0), MAX_WAIT)
            except ValueError:
                pass
        ra = response.headers.get("retry-after")
        if ra:
            try:
                return min(max(float(ra), 0.0), MAX_WAIT)
            except ValueError:
                when = email.utils.parsedate_to_datetime(ra) if ra else None
                if when is not None:
                    return min(max(when.timestamp() - time.time(), 0.0), MAX_WAIT)
    base = min(0.5 * (2**attempt), 8.0)
    return base * (0.5 + random.random() * 0.5)


def should_retry(response: httpx.Response) -> bool:
    mark = (response.headers.get("x-widar-should-retry") or "").lower()
    if mark == "true":
        return True
    if mark == "false":
        return False
    return response.status_code in (408, 429) or response.status_code >= 500


class Core:
    """What every resource calls: one operation, sent with retries."""

    def __init__(
        self,
        api_key: Optional[str] = None,
        *,
        base_url: Optional[str] = None,
        timeout: Optional[float] = None,
        max_retries: Optional[int] = None,
        headers: Optional[Mapping[str, str]] = None,
        http_client: Optional[httpx.Client] = None,
        from_env: bool = True,
    ) -> None:
        # from_env=False: a server acting for many callers passes each
        # caller's key and never lends its own environment's to one that
        # sent none.
        self.api_key = api_key or (os.environ.get("WIDAR_API_KEY") if from_env else None) or None
        self.base_url = check_base_url(base_url or os.environ.get("WIDAR_BASE_URL") or DEFAULT_BASE_URL)
        self.timeout = DEFAULT_TIMEOUT if timeout is None else float(timeout)
        if self.timeout <= 0:
            raise ValueError("timeout must be above 0")
        self.max_retries = DEFAULT_MAX_RETRIES if max_retries is None else int(max_retries)
        if self.max_retries < 0:
            raise ValueError("max_retries must be 0 or more")
        self.headers = dict(headers or {})
        if http_client is not None and http_client.follow_redirects:
            raise ValueError("http_client must not follow redirects: a key is never sent to another address")
        self._http = http_client or httpx.Client(follow_redirects=False)

    def close(self) -> None:
        self._http.close()

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    # ---- every page of a list -------------------------------------------
    def auto_paging_iter(
        self,
        list_method: Any,
        *path: str,
        params: Optional[Mapping[str, Any]] = None,
        max_pages: int = 1000,
        **options: Any,
    ) -> Iterator[Any]:
        """Every item of a list, page after page, following `next_cursor`.

            for record in widar.auto_paging_iter(widar.mark_records.list, params={"limit": 200}):
                print(record["id"], record["content_type"])

        `list_method` is a list operation (`widar.cases.list`); `path` its
        path parameters. It stops at the last page, after `max_pages`
        (raising, with the cursor to resume from), or when a page gives back
        the cursor it was asked with. A refusal raises as the call does.
        """
        if max_pages < 1:
            raise ValueError("max_pages must be 1 or more")
        query = dict(params or {})
        for _ in range(max_pages):
            page = list_method(*path, query, **options)
            if not isinstance(page, Mapping) or "items" not in page:
                # an answer that is a plain list is the whole list
                yield from page or ()
                return
            yield from page["items"]
            cursor = page.get("next_cursor")
            if not page.get("has_more") or not cursor:
                return
            if cursor == query.get("cursor"):
                raise RuntimeError(f"the list gave back the cursor {cursor} it was asked with; stopped there")
            query["cursor"] = cursor
        raise RuntimeError(f"stopped after {max_pages} pages; resume with params cursor={query.get('cursor')}")

    # ---- one operation --------------------------------------------------
    def request(
        self,
        operation: str,
        path: tuple = (),
        params: Optional[Mapping[str, Any]] = None,
        idempotency_key: Optional[str] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[float] = None,
        *,
        content: Optional[bytes] = None,
        content_type: Optional[str] = None,
    ) -> Any:
        """Calls one operation of the API by its id, `systems.get`. With
        `content`, the bytes are the call's body, sent as they are with
        `content_type`, and `params` go in the query (a marking, a
        verification of a file)."""
        from ._resources import OPERATIONS

        if operation not in OPERATIONS:
            raise ValueError(f"no operation {operation!r}")
        method, template, names, _public = OPERATIONS[operation]
        if len(path) != len(names):
            raise ValueError(f"{operation} takes {len(names)} path parameters ({', '.join(names)}), got {len(path)}")
        return self.request_path(method, template, path, params, idempotency_key, headers, timeout, content=content, content_type=content_type)

    def request_path(
        self,
        method: str,
        template: str,
        path: tuple = (),
        params: Optional[Mapping[str, Any]] = None,
        idempotency_key: Optional[str] = None,
        headers: Optional[Mapping[str, str]] = None,
        timeout: Optional[float] = None,
        *,
        content: Optional[bytes] = None,
        content_type: Optional[str] = None,
    ) -> Any:
        """Calls a route by its method and path template, `/v1/systems/{system_id}`,
        with the same retries, errors and idempotency keys as every operation: for a
        route newer than this SDK, or one only a member's sign-in may call."""
        import re

        method = method.upper()
        names = re.findall(r"\{(\w+)\}", template)
        if len(path) != len(names):
            raise ValueError(f"{template} takes {len(names)} path parameters, got {len(path)}")
        url_path = template
        for name, value in zip(names, path):
            if value is None or str(value) == "":
                raise ValueError(f"{name} is required")
            if str(value) in (".", "..") or "/" in str(value) or "\\" in str(value):
                # a dot segment would be normalised away, and the key
                # would reach another route
                raise ValueError(f"{name} is not an id: {str(value)!r}")
            url_path = url_path.replace("{" + name + "}", quote(str(value), safe=""))
        # the key goes to the API's own address and nowhere else
        url = route_url(self.base_url, url_path)
        query: list = []
        body: Optional[bytes] = None
        sent = {"User-Agent": f"widar-python/{VERSION}"}
        if self.api_key:
            sent["Authorization"] = f"Bearer {self.api_key}"
        if content is not None and method in ("GET", "DELETE"):
            raise ValueError(f"a {method} call takes no content")
        if method in ("GET", "DELETE") or content is not None:
            query = [(k, query_value(v)) for k, v in (params or {}).items() if v is not None]
            if content is not None:
                body = bytes(content)
                sent["Content-Type"] = content_type or "application/octet-stream"
        else:
            body = json.dumps(dict(params or {})).encode()
            sent["Content-Type"] = "application/json"
        if method != "GET":
            sent["Idempotency-Key"] = idempotency_key or str(uuid.uuid4())
        sent.update(self.headers)
        sent.update(headers or {})
        response = self._send(method, url, query, sent, body, timeout)
        return self._parse(response)

    def _send(self, method, url, query, headers, body, timeout) -> httpx.Response:
        attempt = 0
        limit = self.timeout if timeout is None else float(timeout)
        while True:
            response = None
            try:
                response = self._http.request(method, url, params=query or None, headers=headers, content=body, timeout=limit)
            except httpx.TimeoutException as e:
                error: WidarError = APITimeoutError(f"No answer within {limit} seconds.", cause=e)
                retry = True
            except httpx.TransportError as e:
                error = APIConnectionError(f"Could not reach the API: {redact_urls(str(e))}", cause=e)
                retry = True
            else:
                if 200 <= response.status_code < 300:
                    return response
                error = error_from_response(response)
                retry = should_retry(response)
            if retry and attempt < self.max_retries:
                time.sleep(wait_of(response, attempt))
                attempt += 1
                continue
            raise error

    @staticmethod
    def _parse(response: httpx.Response) -> Any:
        if response.status_code == 204 or not response.content:
            return None
        kind = (response.headers.get("content-type") or "").split(";")[0].strip().lower()
        if kind == "application/json" or kind.endswith("+json"):
            try:
                return response.json()
            except ValueError as e:
                raise WidarError(f"The API answered {response.status_code} with a body that is not JSON.", status=response.status_code) from e
        return Download(response.content, kind or "application/octet-stream", file_name_of(response.headers.get("content-disposition")), dict(response.headers))

    # ---- files ----------------------------------------------------------
    @staticmethod
    def _read(path: str | os.PathLike, content_type: Optional[str]) -> tuple[Path, bytes, str]:
        p = Path(path)
        try:
            data = p.read_bytes()
        except OSError as e:
            raise ValueError(f"cannot read {p}: {e.strerror}") from e
        kind = content_type or CONTENT_TYPES.get(p.suffix.lower()) or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        return p, data, kind

    def mark_file(self, path: str | os.PathLike, params: Optional[Mapping[str, Any]] = None, *, content_type: Optional[str] = None, idempotency_key: Optional[str] = None) -> Any:
        """Marks, signs and timestamps one file (`markings.create`): the
        file's bytes are sent as they are, `params` (`system` among them) in
        the query. Answers the marked file as a `Download`, its ids in
        `headers` (widar-mark-id, widar-manifest-id, widar-timestamp-id)."""
        _, data, kind = self._read(path, content_type)
        return self.request("markings.create", (), params, idempotency_key, content=data, content_type=kind)

    def verify_file(self, path: str | os.PathLike, params: Optional[Mapping[str, Any]] = None, *, content_type: Optional[str] = None, idempotency_key: Optional[str] = None) -> Any:
        """Verifies one file (`verifications.create`): its bytes sent as they
        are, `params` in the query. Answers the verification's findings."""
        _, data, kind = self._read(path, content_type)
        return self.request("verifications.create", (), params, idempotency_key, content=data, content_type=kind)

    def upload_file(self, path: str | os.PathLike, purpose: str = "document", *, content_type: Optional[str] = None, file_name: Optional[str] = None) -> dict:
        """Uploads one file and answers its upload: `upload_id` to name in a
        marking batch (purpose document, the default), a check of a large file
        (verification) or a long audio or video marking (marking)."""
        p, data, kind = self._read(path, content_type)
        entry = {
            "file_name": file_name or p.name,
            "content_type": kind,
            "byte_size": len(data),
            "checksum": base64.b64encode(hashlib.md5(data).digest()).decode(),
            "sha256": base64.b64encode(hashlib.sha256(data).digest()).decode(),
        }
        answer = self.request("uploads.create", (), {"purpose": purpose, "files": [entry]})
        upload = answer["uploads"][0]
        self._put(upload, data)
        return upload

    def _put(self, upload: Mapping[str, Any], data: bytes) -> None:
        url = upload["url"]
        parts = urlsplit(url)
        if not (parts.scheme == "https" or (parts.scheme == "http" and parts.hostname in LOOPBACK)):
            raise WidarError("The upload address is not https; nothing was sent.", code="upload_failed")
        attempt = 0
        while True:
            response = None
            try:
                response = self._http.request("PUT", url, headers=dict(upload.get("headers") or {}), content=data, timeout=self.timeout)
            except httpx.InvalidURL:
                # refused without its text: the error would carry the signature
                raise WidarError("The upload address is not an address; nothing was sent.", code="upload_failed") from None
            except httpx.TransportError as e:
                error = WidarError(f"Could not reach the storage: {redact_urls(str(e))}", code="upload_failed")
                retry = True
            else:
                if 200 <= response.status_code < 300:
                    return
                error = WidarError(f"The storage refused the file ({response.status_code}).", status=response.status_code, code="upload_failed")
                retry = response.status_code >= 500 or response.status_code == 429
            if retry and attempt < self.max_retries:
                time.sleep(wait_of(response, attempt))
                attempt += 1
                continue
            raise error


class Resource:
    """A group of operations, `client.systems`."""

    def __init__(self, core: Core) -> None:
        self._core = core

    def _call(self, operation, path, params, idempotency_key, headers, timeout, content=None, content_type=None):
        return self._core.request(operation, path, params, idempotency_key, headers, timeout, content=content, content_type=content_type)
