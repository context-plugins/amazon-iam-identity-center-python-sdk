from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribePermissionSetProvisioningStatusRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    provision_permission_set_request_id: str = Field(alias="ProvisionPermissionSetRequestId")
    """The identifier that is provided by the ProvisionPermissionSet call to retrieve the current status of the
    provisioning workflow."""


class DescribePermissionSetProvisioningStatusRequestDict(TypedDict):
    instance_arn: str
    provision_permission_set_request_id: str
