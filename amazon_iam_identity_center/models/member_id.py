from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MemberId(SdkBaseModel):
    """Exactly one member is set."""

    user_id: Optional[str] = Field(default=UNSET, alias="UserId")
    """The identifier for a user in the identity store. You can specify the user by ID or by Amazon Resource Name (ARN).
    For example, user ID a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 or user ARN
    arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""


class MemberIdDict(TypedDict):
    user_id: NotRequired[str]
