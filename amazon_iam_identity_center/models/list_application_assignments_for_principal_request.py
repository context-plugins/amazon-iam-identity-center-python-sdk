from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.principal_type_list_application_assignments_for_principal_request import (
    PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr,
)
from .list_application_assignments_filter import ListApplicationAssignmentsFilter, ListApplicationAssignmentsFilterDict


class ListApplicationAssignmentsForPrincipalRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """Specifies the instance of IAM Identity Center that contains principal and applications."""

    principal_id: str = Field(alias="PrincipalId")
    """Specifies the unique identifier of the principal for which you want to retrieve its assignments."""

    principal_type: PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr = Field(alias="PrincipalType")
    """Specifies the type of the principal for which you want to retrieve its assignments."""

    filter: Optional[ListApplicationAssignmentsFilter] = Field(default=UNSET, alias="Filter")
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies that you want to receive the next page of results. Valid only if you received a NextToken response in
    the previous request. If you did, it indicates that more output is available. Set this parameter to the value
    provided by the previous call's NextToken response to request the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """Specifies the total number of results that you want included in each response. If additional items exist beyond
    the number you specify, the NextToken response element is returned with a value (not null). Include the specified
    value as the NextToken request parameter in the next call to the operation to get the next set of results. Note that
    the service might return fewer results than the maximum even when there are more results available. You should check
    NextToken after every operation to ensure that you receive all of the results."""


class ListApplicationAssignmentsForPrincipalRequestDict(TypedDict):
    instance_arn: str
    principal_id: str
    principal_type: PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr
    filter: NotRequired[ListApplicationAssignmentsFilterDict]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
