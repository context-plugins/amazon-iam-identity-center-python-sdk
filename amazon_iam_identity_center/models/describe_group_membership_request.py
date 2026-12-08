from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGroupMembershipRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    membership_id: str = Field(alias="MembershipId")
    """The identifier for a GroupMembership in an identity store. You can specify the group membership by ID or by
    Amazon Resource Name (ARN). For example, membership ID a1b2c3d4-5678-90ab-cdef-EXAMPLE33333 or membership ARN
    arn:aws:identitystore:::membership/a1b2c3d4-5678-90ab-cdef-EXAMPLE33333."""


class DescribeGroupMembershipRequestDict(TypedDict):
    identity_store_id: str
    membership_id: str
