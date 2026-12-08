from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .external_id import ExternalId, ExternalIdDict


class Group(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    group_id: str = Field(alias="GroupId")
    """The identifier for a group in the identity store."""

    group_arn: str = Field(alias="GroupArn")
    """The Amazon Resource Name (ARN) of the group in the identity store. For example,
    arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""

    revision: str = Field(alias="Revision")
    """The current revision of the group in the identity store. This value changes each time the group is modified. You
    can provide it as the Revision parameter of an UpdateGroup or DeleteGroup request to make the operation conditional
    on the group not having changed. Treat this value as an opaque token: don't parse it or rely on its format or
    ordering."""

    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The display name value for the group. The length limit is 1,024 characters. This value can consist of letters,
    accented characters, symbols, numbers, punctuation, tab, new line, carriage return, space, and nonbreaking space in
    this attribute. This value is specified at the time the group is created and stored as an attribute of the group
    object in the identity store. Prefix search supports a maximum of 1,000 characters for the string."""

    external_ids: Optional[list[ExternalId]] = Field(default=UNSET, alias="ExternalIds")
    """A list of ExternalId objects that contains the identifiers issued to this resource by an external identity
    provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A string containing a description of the specified group."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedAt")
    """The date and time the group was created."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UpdatedAt")
    """The date and time the group was last updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="CreatedBy")
    """The identifier of the user or system that created the group."""

    updated_by: Optional[str] = Field(default=UNSET, alias="UpdatedBy")
    """The identifier of the user or system that last updated the group."""


class GroupDict(TypedDict):
    identity_store_id: str
    group_id: str
    group_arn: str
    revision: str
    display_name: NotRequired[str]
    external_ids: NotRequired[list[ExternalIdDict]]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_by: NotRequired[str]
