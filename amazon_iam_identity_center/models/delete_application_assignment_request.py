from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.principal_type_delete_application_assignment_request import (
    PrincipalTypeDeleteApplicationAssignmentRequestOrStr,
)


class DeleteApplicationAssignmentRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application."""

    principal_id: str = Field(alias="PrincipalId")
    """An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example,
    f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM
    Identity Center Identity Store API Reference."""

    principal_type: PrincipalTypeDeleteApplicationAssignmentRequestOrStr = Field(alias="PrincipalType")
    """The entity type for which the assignment will be deleted."""


class DeleteApplicationAssignmentRequestDict(TypedDict):
    application_arn: str
    principal_id: str
    principal_type: PrincipalTypeDeleteApplicationAssignmentRequestOrStr
