from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason_kms_not_found_exception import ReasonKmsNotFoundExceptionOrStr


class SsoResourceNotFoundExceptionError(SdkBaseModel):
    message: Optional[str] = Field(default=UNSET, alias="Message")
    reason: Optional[ReasonKmsNotFoundExceptionOrStr] = Field(default=UNSET, alias="Reason")
    """The reason for the resource not found exception."""


class SsoResourceNotFoundExceptionErrorDict(TypedDict):
    message: NotRequired[str]
    reason: NotRequired[ReasonKmsNotFoundExceptionOrStr]
