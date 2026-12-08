from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .external_id import ExternalId, ExternalIdDict
from .unique_attribute import UniqueAttribute, UniqueAttributeDict


class AlternateIdentifier(SdkBaseModel):
    """Exactly one member is set."""

    external_id: Optional[ExternalId] = Field(default=UNSET, alias="ExternalId")
    unique_attribute: Optional[UniqueAttribute] = Field(default=UNSET, alias="UniqueAttribute")


class AlternateIdentifierDict(TypedDict):
    external_id: NotRequired[ExternalIdDict]
    unique_attribute: NotRequired[UniqueAttributeDict]
