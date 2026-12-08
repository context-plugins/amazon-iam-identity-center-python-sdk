from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetGroupMembershipIdResponse(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    membership_id: str = Field(alias="MembershipId")
    """The identifier for a GroupMembership in an identity store."""

    membership_arn: str = Field(alias="MembershipArn")
    """The Amazon Resource Name (ARN) of the group membership in the identity store. For example,
    arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333."""


class GetGroupMembershipIdResponseDict(TypedDict):
    identity_store_id: str
    membership_id: str
    membership_arn: str
