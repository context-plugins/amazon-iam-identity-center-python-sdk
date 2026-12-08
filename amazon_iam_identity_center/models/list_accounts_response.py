from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_info import AccountInfo, AccountInfoDict


class ListAccountsResponse(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """The page token client that is used to retrieve the list of accounts."""

    account_list: Optional[list[AccountInfo]] = Field(default=UNSET, alias="accountList")
    """A paginated response with the list of account information and the next token if more results are available."""


class ListAccountsResponseDict(TypedDict):
    next_token: NotRequired[str]
    account_list: NotRequired[list[AccountInfoDict]]
