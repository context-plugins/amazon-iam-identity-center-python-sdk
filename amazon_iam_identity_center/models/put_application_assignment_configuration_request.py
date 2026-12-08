from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class PutApplicationAssignmentConfigurationRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""

    assignment_required: bool = Field(alias="AssignmentRequired")
    """If AssignmentsRequired is true (default value), users don’t have access to the application unless an assignment
    is created using the CreateApplicationAssignment API. If false, all users have access to the application."""


class PutApplicationAssignmentConfigurationRequestDict(TypedDict):
    application_arn: str
    assignment_required: bool
