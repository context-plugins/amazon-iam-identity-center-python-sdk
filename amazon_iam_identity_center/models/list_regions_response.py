from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .region_metadata import RegionMetadata, RegionMetadataDict


class ListRegionsResponse(SdkBaseModel):
    regions: Optional[list[RegionMetadata]] = Field(default=UNSET, alias="Regions")
    """The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or
    REMOVING status."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token to be used in subsequent calls. If the value is null, then there are no more entries."""


class ListRegionsResponseDict(TypedDict):
    regions: NotRequired[list[RegionMetadataDict]]
    next_token: NotRequired[str]
