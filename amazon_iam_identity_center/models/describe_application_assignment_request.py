from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.principal_type_variant_kbcdsz import PrincipalTypeVariantKbcdszOrStr


class DescribeApplicationAssignmentRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""

    principal_id: str = Field(alias="PrincipalId")
    """An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example,
    f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM
    Identity Center Identity Store API Reference."""

    principal_type: PrincipalTypeVariantKbcdszOrStr = Field(alias="PrincipalType")
    """The entity type for which the assignment will be created."""


class DescribeApplicationAssignmentRequestDict(TypedDict):
    application_arn: str
    principal_id: str
    principal_type: PrincipalTypeVariantKbcdszOrStr
