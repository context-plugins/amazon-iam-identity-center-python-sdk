from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DetachManagedPolicyFromPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the PermissionSet from which the policy should be detached."""

    managed_policy_arn: str = Field(alias="ManagedPolicyArn")
    """The Amazon Web Services managed policy ARN to be detached from a permission set."""


class DetachManagedPolicyFromPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    managed_policy_arn: str
