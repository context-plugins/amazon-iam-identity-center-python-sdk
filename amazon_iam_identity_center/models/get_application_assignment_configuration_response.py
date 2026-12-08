from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApplicationAssignmentConfigurationResponse(SdkBaseModel):
    assignment_required: bool = Field(alias="AssignmentRequired")
    """If AssignmentsRequired is true (default value), users don’t have access to the application unless an assignment
    is created using the CreateApplicationAssignment API. If false, all users have access to the application."""


class GetApplicationAssignmentConfigurationResponseDict(TypedDict):
    assignment_required: bool
