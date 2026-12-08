from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_kms_invalid_key_usage_exception import ReasonKmsInvalidKeyUsageExceptionOrStr


class ValidationExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ReasonKmsInvalidKeyUsageExceptionOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the validation exception."""


class ValidationExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonKmsInvalidKeyUsageExceptionOrStr]
