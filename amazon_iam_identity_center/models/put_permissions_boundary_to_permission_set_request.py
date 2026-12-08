from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .permissions_boundary import PermissionsBoundary, PermissionsBoundaryDict


class PutPermissionsBoundaryToPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the PermissionSet."""

    permissions_boundary: PermissionsBoundary = Field(alias="PermissionsBoundary")


class PutPermissionsBoundaryToPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    permissions_boundary: PermissionsBoundaryDict
