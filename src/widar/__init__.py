"""The widar API from Python: one method per operation, typed errors,
retries with idempotency keys, files sent as they are, and uploads.

    from widar import Widar

    widar = Widar()  # reads WIDAR_API_KEY
    marked = widar.mark_file("photo.png", {"system": "sys_..."})
    print(marked.headers["widar-mark-id"])
"""

from ._core import DEFAULT_BASE_URL, DEFAULT_MAX_RETRIES, DEFAULT_TIMEOUT, Core, Download
from ._errors import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    BadRequestError,
    ConflictError,
    InsufficientCreditError,
    WidarError,
    NotFoundError,
    PermissionDeniedError,
    RateLimitError,
    RequestTooLargeError,
    ServerError,
    ServiceUnavailableError,
    ValidationError,
)
from ._resources import OPERATIONS, Resources
from ._version import VERSION


class Widar(Core, Resources):
    """A client of the widar API. Safe to share between threads.

    Every argument is optional: the key falls back to `WIDAR_API_KEY`, the
    address to `WIDAR_BASE_URL`, then https://api.widar.com.
    """

    def __init__(self, api_key=None, **options) -> None:
        Core.__init__(self, api_key, **options)
        self._attach()


__all__ = [
    "Widar",
    "Download",
    "OPERATIONS",
    "VERSION",
    "DEFAULT_BASE_URL",
    "DEFAULT_TIMEOUT",
    "DEFAULT_MAX_RETRIES",
    "WidarError",
    "BadRequestError",
    "AuthenticationError",
    "InsufficientCreditError",
    "PermissionDeniedError",
    "NotFoundError",
    "ConflictError",
    "RequestTooLargeError",
    "ValidationError",
    "RateLimitError",
    "ServiceUnavailableError",
    "ServerError",
    "APIConnectionError",
    "APITimeoutError",
]
