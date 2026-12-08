from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_describe_region_response import StatusDescribeRegionResponseOrStr


class DescribeRegionResponse(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The Amazon Web Services Region name."""

    status: Optional[StatusDescribeRegionResponseOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region replication
    workflow is in progress), or REMOVING (Region removal workflow is in progress)."""

    added_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AddedDate")
    """The timestamp when the Region was added to the IAM Identity Center instance. For the primary Region, this is the
    IAM Identity Center instance creation time."""

    is_primary_region: Optional[bool] = Field(default=UNSET, alias="IsPrimaryRegion")
    """Indicates whether this is the primary Region where the IAM Identity Center instance was originally enabled. For
    more information on the difference between the primary Region and additional Regions, see IAM Identity Center User
    Guide"""


class DescribeRegionResponseDict(TypedDict):
    region_name: NotRequired[str]
    status: NotRequired[StatusDescribeRegionResponseOrStr]
    added_date: NotRequired[RFC3339DateTime]
    is_primary_region: NotRequired[bool]
