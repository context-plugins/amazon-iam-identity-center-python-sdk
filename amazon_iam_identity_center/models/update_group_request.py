from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_operation import AttributeOperation, AttributeOperationDict


class UpdateGroupRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    group_id: str = Field(alias="GroupId")
    """The identifier for a group in the identity store. You can specify the group by ID or by Amazon Resource Name
    (ARN). For example, group ID a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 or group ARN
    arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""

    operations: list[AttributeOperation] = Field(alias="Operations")
    """A list of AttributeOperation objects to apply to the requested group. These operations might add, replace, or
    remove an attribute. For more information on the attributes that can be added, replaced, or removed, see Group."""

    revision: Optional[str] = Field(default=UNSET, alias="Revision")
    """The expected current revision of the group. When you provide this value, the update is applied only if it matches
    the current revision of the group in the identity store, which prevents you from overwriting concurrent changes. If
    the value doesn't match, the operation fails with a ConflictException. If you don't provide this value, the update
    is applied unconditionally."""


class UpdateGroupRequestDict(TypedDict):
    identity_store_id: str
    group_id: str
    operations: list[AttributeOperationDict]
    revision: NotRequired[str]
