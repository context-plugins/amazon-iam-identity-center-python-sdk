from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListCustomerManagedPolicyReferencesInPermissionSetRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""

    permission_set_arn: str = Field(alias="PermissionSetArn")
    """The ARN of the PermissionSet."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to display for the list call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListCustomerManagedPolicyReferencesInPermissionSetRequestDict(TypedDict):
    instance_arn: str
    permission_set_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
