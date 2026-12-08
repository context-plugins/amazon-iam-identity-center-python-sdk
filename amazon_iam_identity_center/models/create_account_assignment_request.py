from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.principal_type_variant_kbcdsz import PrincipalTypeVariantKbcdszOrStr


class CreateAccountAssignmentRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    target_id: str = Field(alias="TargetId")
    """TargetID is an Amazon Web Services account identifier, (For example, 123456789012)."""

    target_type: Literal["AWS_ACCOUNT"] = Field(default="AWS_ACCOUNT", alias="TargetType")
    """The entity type for which the assignment will be created."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the permission set that the admin wants to grant the principal access to."""

    principal_type: PrincipalTypeVariantKbcdszOrStr = Field(alias="PrincipalType")
    """The entity type for which the assignment will be created."""

    principal_id: str = Field(alias="PrincipalId")
    """An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example,
    f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM
    Identity Center Identity Store API Reference."""


class CreateAccountAssignmentRequestDict(TypedDict):
    instance_arn: str
    target_id: str
    target_type: Literal["AWS_ACCOUNT"]
    permission_set_arn: str
    principal_type: PrincipalTypeVariantKbcdszOrStr
    principal_id: str
