from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_kms_throttling_exception import ReasonKmsThrottlingExceptionOrStr


class ThrottlingExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ReasonKmsThrottlingExceptionOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the throttling exception."""


class ThrottlingExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonKmsThrottlingExceptionOrStr]
