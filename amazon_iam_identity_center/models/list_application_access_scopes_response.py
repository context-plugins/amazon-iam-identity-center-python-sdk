from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scope_details import ScopeDetails, ScopeDetailsDict


class ListApplicationAccessScopesResponse(SdkBaseModel):
    scopes: list[ScopeDetails] = Field(alias="Scopes")
    """An array list of access scopes and their authorized targets that are associated with the application."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationAccessScopesResponseDict(TypedDict):
    scopes: list[ScopeDetailsDict]
    next_token: NotRequired[str]
