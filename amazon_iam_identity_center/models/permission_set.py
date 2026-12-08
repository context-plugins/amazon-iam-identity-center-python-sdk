from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class PermissionSet(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the permission set."""

    permission_set_arn: Optional[str] = Field(default=UNSET, alias="PermissionSetArn")
    """The ARN of the permission set. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web
    Services Service Namespaces in the Amazon Web Services General Reference."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the PermissionSet."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date that the permission set was created."""

    session_duration: Optional[str] = Field(default=UNSET, alias="SessionDuration")
    """The length of time that the application user sessions are valid for in the ISO-8601 standard."""

    relay_state: Optional[str] = Field(default=UNSET, alias="RelayState")
    """Used to redirect users within the application during the federation authentication process."""


class PermissionSetDict(TypedDict):
    name: NotRequired[str]
    permission_set_arn: NotRequired[str]
    description: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    session_duration: NotRequired[str]
    relay_state: NotRequired[str]
