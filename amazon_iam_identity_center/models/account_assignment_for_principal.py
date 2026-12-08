from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type_aws_single_sign_on_operations_api import PrincipalTypeAwsSingleSignOnOperationsApiOrStr


class AccountAssignmentForPrincipal(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The account ID number of the Amazon Web Services account."""

    permission_set_arn: Optional[str] = Field(default=UNSET, alias="PermissionSetArn")
    """The ARN of the IAM Identity Center permission set assigned to this principal for this Amazon Web Services
    account."""

    principal_id: Optional[str] = Field(default=UNSET, alias="PrincipalId")
    """The ID of the principal."""

    principal_type: Optional[PrincipalTypeAwsSingleSignOnOperationsApiOrStr] = Field(
        default=UNSET, alias="PrincipalType"
    )
    """The type of the principal."""


class AccountAssignmentForPrincipalDict(TypedDict):
    account_id: NotRequired[str]
    permission_set_arn: NotRequired[str]
    principal_id: NotRequired[str]
    principal_type: NotRequired[PrincipalTypeAwsSingleSignOnOperationsApiOrStr]
