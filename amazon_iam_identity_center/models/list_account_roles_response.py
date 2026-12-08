from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_info import RoleInfo, RoleInfoDict


class ListAccountRolesResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The page token client that is used to retrieve the list of accounts."""

    role_list: Optional[list[RoleInfo]] = Field(default=UNSET, alias="roleList")
    """A paginated response with the list of roles and the next token if more results are available."""


class ListAccountRolesResponseDict(TypedDict):
    next_token: NotRequired[str]
    role_list: NotRequired[list[RoleInfoDict]]
