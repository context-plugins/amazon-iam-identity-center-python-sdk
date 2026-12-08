from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_assignment import AccountAssignment, AccountAssignmentDict


class ListAccountAssignmentsResponse(SdkBaseModel):
    account_assignments: Optional[list[AccountAssignment]] = Field(default=UNSET, alias="AccountAssignments")
    """The list of assignments that match the input Amazon Web Services account and permission set."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListAccountAssignmentsResponseDict(TypedDict):
    account_assignments: NotRequired[list[AccountAssignmentDict]]
    next_token: NotRequired[str]
