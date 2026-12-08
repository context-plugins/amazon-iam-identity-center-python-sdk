from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeletePermissionsBoundaryFromPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the PermissionSet."""


class DeletePermissionsBoundaryFromPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
