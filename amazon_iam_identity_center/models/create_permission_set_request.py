from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreatePermissionSetRequest(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the PermissionSet."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the PermissionSet."""

    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    session_duration: Optional[str] = Field(default=UNSET, alias="SessionDuration")
    """The length of time that the application user sessions are valid in the ISO-8601 standard."""

    relay_state: Optional[str] = Field(default=UNSET, alias="RelayState")
    """Used to redirect users within the application during the federation authentication process."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to attach to the new PermissionSet."""


class CreatePermissionSetRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    instance_arn: str
    session_duration: NotRequired[str]
    relay_state: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
