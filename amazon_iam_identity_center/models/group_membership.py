from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .member_id import MemberId, MemberIdDict


class GroupMembership(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    membership_id: str = Field(alias="MembershipId")
    """The identifier for a GroupMembership object in an identity store."""

    membership_arn: str = Field(alias="MembershipArn")
    """The Amazon Resource Name (ARN) of the group membership in the identity store. For example,
    arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The identifier for a group in the identity store."""

    member_id: Optional[MemberId] = Field(default=UNSET, alias="MemberId")
    """Exactly one member is set."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time the group membership was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time the group membership was last updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier of the user or system that created the group membership."""

    updated_by: Optional[str] = Field(default=UNSET, alias="UpdatedBy")
    """The identifier of the user or system that last updated the group membership."""


class GroupMembershipDict(TypedDict):
    identity_store_id: str
    membership_id: str
    membership_arn: str
    group_id: NotRequired[str]
    member_id: NotRequired[MemberIdDict]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
