from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_assignment_for_principal import AccountAssignmentForPrincipal, AccountAssignmentForPrincipalDict


class ListAccountAssignmentsForPrincipalResponse(SdkBaseModel):
    account_assignments: Optional[list[AccountAssignmentForPrincipal]] = Field(
        default=UNSET, alias="AccountAssignments"
    )
    """An array list of the account assignments for the principal."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListAccountAssignmentsForPrincipalResponseDict(TypedDict):
    account_assignments: NotRequired[list[AccountAssignmentForPrincipalDict]]
    next_token: NotRequired[str]
