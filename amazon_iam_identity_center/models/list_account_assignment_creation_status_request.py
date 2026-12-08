from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .operation_status_filter import OperationStatusFilter, OperationStatusFilterDict


class ListAccountAssignmentCreationStatusRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to display for the assignment."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""

    filter: Optional[OperationStatusFilter] = Field(default=UNSET, alias="Filter")


class ListAccountAssignmentCreationStatusRequestDict(TypedDict):
    instance_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filter: NotRequired[OperationStatusFilterDict]
