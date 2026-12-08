from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetGroupIdResponse(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    group_id: str = Field(alias="GroupId")
    """The identifier for a group in the identity store."""

    group_arn: str = Field(alias="GroupArn")
    """The Amazon Resource Name (ARN) of the group in the identity store. For example,
    arn:aws:identitystore:::group/a1b2c3d4-5678-90ab-cdef-EXAMPLE22222."""


class GetGroupIdResponseDict(TypedDict):
    identity_store_id: str
    group_id: str
    group_arn: str
