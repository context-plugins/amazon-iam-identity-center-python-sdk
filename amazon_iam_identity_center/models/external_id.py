from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ExternalId(SdkBaseModel):
    issuer: str = Field(alias="Issuer")
    """The issuer for an external identifier."""

    id: str = Field(alias="Id")
    """The identifier issued to this resource by an external identity provider."""


class ExternalIdDict(TypedDict):
    issuer: str
    id: str
