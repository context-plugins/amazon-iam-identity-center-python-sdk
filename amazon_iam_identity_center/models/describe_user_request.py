from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DescribeUserRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store, such as d-1234567890. In this example, d- is a fixed
    prefix, and 1234567890 is a randomly generated string that contains numbers and lower case letters. This value is
    generated at the time that a new identity store is created. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    user_id: str = Field(alias="UserId")
    """The identifier for a user in the identity store. You can specify the user by ID or by Amazon Resource Name (ARN).
    For example, user ID a1b2c3d4-5678-90ab-cdef-EXAMPLE11111 or user ARN
    arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""

    extensions: Optional[list[str]] = Field(default=UNSET, alias="Extensions")
    """A collection of extension names indicating what extensions the service should retrieve alongside other user
    attributes. aws:identitystore:enterprise is the only supported extension name."""


class DescribeUserRequestDict(TypedDict):
    identity_store_id: str
    user_id: str
    extensions: NotRequired[list[str]]
