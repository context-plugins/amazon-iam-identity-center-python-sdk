from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .grant_item import GrantItem, GrantItemDict


class ListApplicationGrantsResponse(SdkBaseModel):
    grants: list[GrantItem] = Field(alias="Grants")
    """An array list of structures that describe the requested grants."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationGrantsResponseDict(TypedDict):
    grants: list[GrantItemDict]
    next_token: NotRequired[str]
