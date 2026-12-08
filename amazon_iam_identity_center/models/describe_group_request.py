from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeGroupRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store, such as d-1234567890. In this example, d- is a fixed
    prefix, and 1234567890 is a randomly generated string that contains numbers and lower case letters. This value is
    generated at the time that a new identity store is created. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    group_id: str = Field(alias="GroupId")
    """The identifier for a group in the identity store. You can specify the group by ID or by Amazon Resource Name
    (ARN). For example, group ID a1b2c3d4-5678-90ab-cdef-EXAMPLE22222 or group ARN
    arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""


class DescribeGroupRequestDict(TypedDict):
    identity_store_id: str
    group_id: str
