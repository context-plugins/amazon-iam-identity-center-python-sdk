from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .member_id import MemberId, MemberIdDict


class CreateGroupMembershipRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    group_id: str = Field(alias="GroupId")
    """The identifier for a group in the identity store. You can specify the group by ID or by Amazon Resource Name
    (ARN). For example, group ID a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 or group ARN
    arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""

    member_id: MemberId = Field(alias="MemberId")
    """Exactly one member is set."""


class CreateGroupMembershipRequestDict(TypedDict):
    identity_store_id: str
    group_id: str
    member_id: MemberIdDict
