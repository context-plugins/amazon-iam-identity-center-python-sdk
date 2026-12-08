from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type_variant_kbcdsz import PrincipalTypeVariantKbcdszOrStr


class AccountAssignment(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The identifier of the Amazon Web Services account."""

    permission_set_arn: Optional[str] = Field(default=UNSET, alias="PermissionSetArn")
    """The ARN of the permission set. For more information about ARNs, see Amazon Resource Names (ARNs) and Amazon Web
    Services Service Namespaces in the Amazon Web Services General Reference."""

    principal_type: Optional[PrincipalTypeVariantKbcdszOrStr] = Field(default=UNSET, alias="PrincipalType")
    """The entity type for which the assignment will be created."""

    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """An identifier for an object in IAM Identity Center, such as a user or group. PrincipalIds are GUIDs (For example,
    f81d4fae-7dec-11d0-a765-00a0c91e6bf6). For more information about PrincipalIds in IAM Identity Center, see the IAM
    Identity Center Identity Store API Reference."""


class AccountAssignmentDict(TypedDict):
    account_id: NotRequired[str]
    permission_set_arn: NotRequired[str]
    principal_type: NotRequired[PrincipalTypeVariantKbcdszOrStr]
    principal_id: NotRequired[str]
