from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.region_scope import RegionScopeOrStr


class ListInstancesRequest(SdkBaseModel):
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to display for the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""

    region_scope: Optional[RegionScopeOrStr] = Field(default=UNSET, alias="RegionScope")
    """Specifies which Amazon Web Services Regions to list IAM Identity Center instances from. Valid values:
    CURRENT_REGION - Lists only the instances in the Region that you call this API from. ALL_REGIONS - Lists the
    instances that the caller owns or that are shared with the caller across all Regions. If you don't specify a value,
    the default is CURRENT_REGION."""


class ListInstancesRequestDict(TypedDict):
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    region_scope: NotRequired[RegionScopeOrStr]
