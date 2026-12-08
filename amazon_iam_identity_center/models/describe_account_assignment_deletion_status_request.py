from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeAccountAssignmentDeletionStatusRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    account_assignment_deletion_request_id: str = Field(alias="AccountAssignmentDeletionRequestId")
    """The identifier that is used to track the request operation progress."""


class DescribeAccountAssignmentDeletionStatusRequestDict(TypedDict):
    instance_arn: str
    account_assignment_deletion_request_id: str
