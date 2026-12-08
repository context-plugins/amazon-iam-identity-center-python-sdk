from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListPermissionSetsProvisionedToAccountResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""

    permission_sets: Optional[list[str]] = Field(default=UNSET, alias="PermissionSets")
    """Defines the level of access that an Amazon Web Services account has."""


class ListPermissionSetsProvisionedToAccountResponseDict(TypedDict):
    next_token: NotRequired[str]
    permission_sets: NotRequired[list[str]]
