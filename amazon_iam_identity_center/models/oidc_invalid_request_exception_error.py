from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_kms_not_found_exception_aws_single_sign_on_operations_api import (
    ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr,
)


class OidcInvalidRequestExceptionError(SdkBaseModel):
    error: Optional[str] = UNSET
    """Single error code. For this exception the value will be invalid_request."""

    reason: Optional[ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr] = UNSET
    """A string that uniquely identifies a reason for the error."""

    error_description: Optional[str] = UNSET
    """Human-readable text providing additional information, used to assist the client developer in understanding the
    error that occurred."""


class OidcInvalidRequestExceptionErrorDict(TypedDict):
    error: NotRequired[str]
    reason: NotRequired[ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr]
    error_description: NotRequired[str]
