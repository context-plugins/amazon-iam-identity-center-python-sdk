from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type import PrincipalTypeOrStr


class ApplicationAssignmentForPrincipal(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The ARN of the application to which the specified principal is assigned."""

    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """The unique identifier of the principal assigned to the application."""

    principal_type: Optional[PrincipalTypeOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The type of the principal assigned to the application."""


class ApplicationAssignmentForPrincipalDict(TypedDict):
    application_arn: NotRequired[str]
    principal_id: NotRequired[str]
    principal_type: NotRequired[PrincipalTypeOrStr]
