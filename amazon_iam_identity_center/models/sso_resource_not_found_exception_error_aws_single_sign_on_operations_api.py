from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_kms_not_found_exception_without_kms_invalid_key_usage_exception import (
    ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr,
)


class SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApi(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr] = Field(
        default=UNSET, alias="Reason"
    )
    """The reason for the resource not found exception."""


class SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApiDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr]
