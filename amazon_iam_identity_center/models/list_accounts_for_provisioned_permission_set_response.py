from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAccountsForProvisionedPermissionSetResponse(SdkBaseModel):
    account_ids: Optional[list[str]] = Field(default=UNSET, alias="AccountIds")
    """The list of Amazon Web Services AccountIds."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListAccountsForProvisionedPermissionSetResponseDict(TypedDict):
    account_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
