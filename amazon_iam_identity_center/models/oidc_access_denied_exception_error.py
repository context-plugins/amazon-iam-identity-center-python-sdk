from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_variant_xztcaq import ReasonVariantXztcaqOrStr


class OidcAccessDeniedExceptionError(SdkBaseModel):
    error: Optional[str] = UNSET
    """Single error code. For this exception the value will be access_denied."""

    reason: Optional[ReasonVariantXztcaqOrStr] = UNSET
    """A string that uniquely identifies a reason for the error."""

    error_description: Optional[str] = UNSET
    """Human-readable text providing additional information, used to assist the client developer in understanding the
    error that occurred."""


class OidcAccessDeniedExceptionErrorDict(TypedDict):
    error: NotRequired[str]
    reason: NotRequired[ReasonVariantXztcaqOrStr]
    error_description: NotRequired[str]
