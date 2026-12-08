from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateGroupRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """A string containing the name of the group. This value is commonly displayed when the group is referenced.
    Administrator and AWSAdministrators are reserved names and can't be used for users or groups."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A string containing the description of the group."""


class CreateGroupRequestDict(TypedDict):
    identity_store_id: str
    display_name: NotRequired[str]
    description: NotRequired[str]
