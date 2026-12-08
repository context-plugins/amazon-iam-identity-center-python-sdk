from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .alternate_identifier import AlternateIdentifier, AlternateIdentifierDict


class GetGroupIdRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    alternate_identifier: AlternateIdentifier = Field(alias="AlternateIdentifier")
    """Exactly one member is set."""


class GetGroupIdRequestDict(TypedDict):
    identity_store_id: str
    alternate_identifier: AlternateIdentifierDict
