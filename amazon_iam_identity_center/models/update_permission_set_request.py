from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdatePermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the permission set."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the PermissionSet."""

    session_duration: Optional[str] = Field(default=UNSET, alias="SessionDuration")
    """The length of time that the application user sessions are valid for in the ISO-8601 standard."""

    relay_state: Optional[str] = Field(default=UNSET, alias="RelayState")
    """Used to redirect users within the application during the federation authentication process."""


class UpdatePermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    description: NotRequired[str]
    session_duration: NotRequired[str]
    relay_state: NotRequired[str]
