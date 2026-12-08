from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.provisioning_status_list_permission_sets_provisioned_to_account_request import (
    ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr,
)


class ListPermissionSetsProvisionedToAccountRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    account_id: str = Field(alias="AccountId")
    """The identifier of the Amazon Web Services account from which to list the assignments."""

    provisioning_status: Optional[ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr] = Field(
        default=UNSET, alias="ProvisioningStatus"
    )
    """The status object for the permission set provisioning operation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to display for the assignment."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListPermissionSetsProvisionedToAccountRequestDict(TypedDict):
    instance_arn: str
    account_id: str
    provisioning_status: NotRequired[ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
