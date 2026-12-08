from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_region_metadata import StatusRegionMetadataOrStr


class RegionMetadata(SdkBaseModel):
    region_name: Optional[str] = Field(default=UNSET, alias="RegionName")
    """The Amazon Web Services Region name."""

    status: Optional[StatusRegionMetadataOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the Region. Valid values are ACTIVE (Region is operational), ADDING (Region extension
    workflow is in progress), or REMOVING (Region removal workflow is in progress)."""

    added_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AddedDate")
    """The timestamp when the Region was added to the IAM Identity Center instance. For the primary Region, this is the
    instance creation time."""

    is_primary_region: Optional[bool] = Field(default=UNSET, alias="IsPrimaryRegion")
    """Indicates whether this is the primary Region where the IAM Identity Center instance was originally enabled. The
    primary Region cannot be removed."""


class RegionMetadataDict(TypedDict):
    region_name: NotRequired[str]
    status: NotRequired[StatusRegionMetadataOrStr]
    added_date: NotRequired[RFC3339DateTime]
    is_primary_region: NotRequired[bool]
