from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.grant_type_grant_item import GrantTypeGrantItemOrStr
from .grant import Grant, GrantDict


class GrantItem(SdkBaseModel):
    grant_type: GrantTypeGrantItemOrStr = Field(alias="GrantType")
    """The type of the selected grant."""

    grant: Grant = Field(alias="Grant")
    """Exactly one member is set."""


class GrantItemDict(TypedDict):
    grant_type: GrantTypeGrantItemOrStr
    grant: GrantDict
