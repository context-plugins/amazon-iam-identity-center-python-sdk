from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.principal_type import PrincipalTypeOrStr


class ApplicationAssignment(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """The ARN of the application that has principals assigned."""

    principal_id: str = Field(alias="PrincipalId")
    """The unique identifier of the principal assigned to the application."""

    principal_type: PrincipalTypeOrStr = Field(alias="PrincipalType")
    """The type of the principal assigned to the application."""


class ApplicationAssignmentDict(TypedDict):
    application_arn: str
    principal_id: str
    principal_type: PrincipalTypeOrStr
