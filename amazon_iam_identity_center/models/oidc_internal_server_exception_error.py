from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OidcInternalServerExceptionError(SdkBaseModel):
    error: Optional[str] = UNSET
    """Single error code. For this exception the value will be server_error."""

    error_description: Optional[str] = UNSET
    """Human-readable text providing additional information, used to assist the client developer in understanding the
    error that occurred."""


class OidcInternalServerExceptionErrorDict(TypedDict):
    error: NotRequired[str]
    error_description: NotRequired[str]
