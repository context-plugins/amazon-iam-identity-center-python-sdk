from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type_variant_kbcdsz import PrincipalTypeVariantKbcdszOrStr


class DescribeApplicationAssignmentResponse(SdkBaseModel):
    principal_type: Optional[PrincipalTypeVariantKbcdszOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The entity type for which the assignment will be created."""

    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example,
    f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM
    Identity Center Identity Store API Reference."""

    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""


class DescribeApplicationAssignmentResponseDict(TypedDict):
    principal_type: NotRequired[PrincipalTypeVariantKbcdszOrStr]
    principal_id: NotRequired[str]
    application_arn: NotRequired[str]
