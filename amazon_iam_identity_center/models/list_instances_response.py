from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_metadata import InstanceMetadata, InstanceMetadataDict


class ListInstancesResponse(SdkBaseModel):
    instances: Optional[list[InstanceMetadata]] = Field(default=UNSET, alias="Instances")
    """Lists the IAM Identity Center instances that the caller has access to."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListInstancesResponseDict(TypedDict):
    instances: NotRequired[list[InstanceMetadataDict]]
    next_token: NotRequired[str]
