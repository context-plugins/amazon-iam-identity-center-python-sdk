from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.target_type_provision_permission_set_request import TargetTypeProvisionPermissionSetRequestOrStr


class ProvisionPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the permission set."""

    target_id: Optional[str] = Field(default=UNSET, alias="TargetId")
    """TargetID is an Amazon Web Services account identifier, (For example, 123456789012)."""

    target_type: TargetTypeProvisionPermissionSetRequestOrStr = Field(alias="TargetType")
    """The entity type for which the assignment will be created."""


class ProvisionPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    target_id: NotRequired[str]
    target_type: TargetTypeProvisionPermissionSetRequestOrStr
