from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provisioning_status import ProvisioningStatusOrStr


class ListAccountsForProvisionedPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the PermissionSet from which the associated Amazon Web Services accounts will be listed."""

    provisioning_status: Optional[ProvisioningStatusOrStr] = Field(default=UNSET, alias="ProvisioningStatus")
    """The permission set provisioning status for an Amazon Web Services account."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to display for the PermissionSet."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListAccountsForProvisionedPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    provisioning_status: NotRequired[ProvisioningStatusOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
