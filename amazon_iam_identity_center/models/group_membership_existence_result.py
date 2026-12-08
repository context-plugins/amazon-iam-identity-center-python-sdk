from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .member_id import MemberId, MemberIdDict


class GroupMembershipExistenceResult(SdkBaseModel):
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The identifier for a group in the identity store."""

    member_id: Optional[MemberId] = Field(default=UNSET, alias="MemberId")
    """Exactly one member is set."""

    membership_exists: Optional[bool] = Field(default=UNSET, alias="MembershipExists")
    """Indicates whether a membership relation exists or not."""


class GroupMembershipExistenceResultDict(TypedDict):
    group_id: NotRequired[str]
    member_id: NotRequired[MemberIdDict]
    membership_exists: NotRequired[bool]
