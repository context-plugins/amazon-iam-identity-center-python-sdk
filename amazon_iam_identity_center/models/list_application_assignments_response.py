from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_assignment import ApplicationAssignment, ApplicationAssignmentDict


class ListApplicationAssignmentsResponse(SdkBaseModel):
    application_assignments: Optional[list[ApplicationAssignment]] = Field(
        default=UNSET, alias="ApplicationAssignments"
    )
    """The list of users assigned to an application."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationAssignmentsResponseDict(TypedDict):
    application_assignments: NotRequired[list[ApplicationAssignmentDict]]
    next_token: NotRequired[str]
