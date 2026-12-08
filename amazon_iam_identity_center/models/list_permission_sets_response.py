from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPermissionSetsResponse(SdkBaseModel):
    permission_sets: Optional[list[str]] = Field(default=UNSET, alias="PermissionSets")
    """Defines the level of access on an Amazon Web Services account."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListPermissionSetsResponseDict(TypedDict):
    permission_sets: NotRequired[list[str]]
    next_token: NotRequired[str]
