from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetUserIdResponse(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    user_id: str = Field(alias="UserId")
    """The identifier for a user in the identity store."""

    user_arn: str = Field(alias="UserArn")
    """The Amazon Resource Name (ARN) of the user in the identity store. For example,
    arn:aws:identitystore:::user/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111."""


class GetUserIdResponseDict(TypedDict):
    identity_store_id: str
    user_id: str
    user_arn: str
