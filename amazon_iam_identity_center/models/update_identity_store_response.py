from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UpdateIdentityStoreResponse(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store."""

    identity_store_arn: str = Field(alias="IdentityStoreArn")
    """The Amazon Resource Name (ARN) of the identity store. For example,
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""


class UpdateIdentityStoreResponseDict(TypedDict):
    identity_store_id: str
    identity_store_arn: str
