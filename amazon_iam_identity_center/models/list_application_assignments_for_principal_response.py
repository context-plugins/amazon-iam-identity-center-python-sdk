from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_assignment_for_principal import (
    ApplicationAssignmentForPrincipal,
    ApplicationAssignmentForPrincipalDict,
)


class ListApplicationAssignmentsForPrincipalResponse(SdkBaseModel):
    application_assignments: Optional[list[ApplicationAssignmentForPrincipal]] = Field(
        default=UNSET, alias="ApplicationAssignments"
    )
    """An array list of the application assignments for the specified principal."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationAssignmentsForPrincipalResponseDict(TypedDict):
    application_assignments: NotRequired[list[ApplicationAssignmentForPrincipalDict]]
    next_token: NotRequired[str]
