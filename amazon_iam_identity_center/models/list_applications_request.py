from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .list_applications_filter import ListApplicationsFilter, ListApplicationsFilterDict


class ListApplicationsRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center application under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the total number of results that you want included in each response. If additional items exist beyond
    the number you specify, the NextToken response element is returned with a value (not null). Include the specified
    value as the NextToken request parameter in the next call to the operation to get the next set of results. Note that
    the service might return fewer results than the maximum even when there are more results available. You should check
    NextToken after every operation to ensure that you receive all of the results."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies that you want to receive the next page of results. Valid only if you received a NextToken response in
    the previous request. If you did, it indicates that more output is available. Set this parameter to the value
    provided by the previous call's NextToken response to request the next page of results."""

    filter: Optional[ListApplicationsFilter] = Field(default=UNSET, alias="Filter")


class ListApplicationsRequestDict(TypedDict):
    instance_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filter: NotRequired[ListApplicationsFilterDict]
