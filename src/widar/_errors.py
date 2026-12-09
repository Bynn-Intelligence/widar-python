"""Every error the SDK raises: one base class, one class a kind of answer."""

from __future__ import annotations

import json
from typing import Any, Optional


class WidarError(Exception):
    """The base of every error. `status` is None when no answer came."""

    def __init__(
        self,
        message: str,
        *,
        status: Optional[int] = None,
        code: Optional[str] = None,
        request_id: Optional[str] = None,
        doc_url: Optional[str] = None,
        issues: Optional[list] = None,
        details: Optional[dict] = None,
        retry_after: Optional[float] = None,
        body: Any = None,
        cause: Optional[BaseException] = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.code = code
        self.request_id = request_id
        self.doc_url = doc_url
        self.issues = issues
        self.details = details
        self.retry_after = retry_after
        self.body = body
        if cause is not None:
            self.__cause__ = cause

    def __str__(self) -> str:
        head = f"{self.status} {self.code}: " if self.status and self.code else ""
        tail = f" (request {self.request_id})" if self.request_id else ""
        return f"{head}{self.message}{tail}"


class BadRequestError(WidarError):
    """400: the call is not well formed."""


class AuthenticationError(WidarError):
    """401: no key, or a key the API does not accept."""


class InsufficientCreditError(WidarError):
    """402: the workspace has nothing left to pay with."""


class PermissionDeniedError(WidarError):
    """403: the key or its workspace may not make this call."""


class NotFoundError(WidarError):
    """404: no such object in this workspace and mode."""


class ConflictError(WidarError):
    """409: the object is not in a state that allows the call."""


class RequestTooLargeError(WidarError):
    """413: the body or the file is too large."""


class ValidationError(WidarError):
    """422: a value does not fit; `issues` says which."""


class RateLimitError(WidarError):
    """429: too many calls; wait `retry_after` seconds."""


class ServiceUnavailableError(WidarError):
    """503: not now; wait `retry_after` seconds."""


class ServerError(WidarError):
    """Any other 5xx."""


class APIConnectionError(WidarError):
    """The API could not be reached; no answer came."""


class APITimeoutError(APIConnectionError):
    """No answer came within the timeout."""


BY_STATUS = {
    400: BadRequestError,
    401: AuthenticationError,
    402: InsufficientCreditError,
    403: PermissionDeniedError,
    404: NotFoundError,
    409: ConflictError,
    413: RequestTooLargeError,
    422: ValidationError,
    429: RateLimitError,
    503: ServiceUnavailableError,
}


def _retry_after(headers) -> Optional[float]:
    ms = headers.get("retry-after-ms")
    if ms:
        try:
            return float(ms) / 1000.0
        except ValueError:
            pass
    ra = headers.get("retry-after")
    if ra:
        try:
            return float(ra)
        except ValueError:
            return None
    return None


def error_from_response(response) -> WidarError:
    status = response.status_code
    cls = BY_STATUS.get(status) or (ServerError if status >= 500 else WidarError)
    body: Any = None
    try:
        body = json.loads(response.content) if response.content else None
    except ValueError:
        body = None
    err = body.get("error") if isinstance(body, dict) and isinstance(body.get("error"), dict) else None
    request_id = response.headers.get("x-request-id") or response.headers.get("x-widar-request-id")
    if err is None:
        message = f"The API answered {status} with no error body."
        return cls(message, status=status, request_id=request_id, body=body, retry_after=_retry_after(response.headers))
    return cls(
        err.get("message") or "",
        status=status,
        code=err.get("code"),
        request_id=request_id,
        doc_url=err.get("doc_url"),
        issues=err.get("issues"),
        details=err.get("details"),
        retry_after=_retry_after(response.headers),
        body=body,
    )
