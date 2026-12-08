from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_remove_region_response import StatusRemoveRegionResponseOrStr


class RemoveRegionResponse(SdkBaseModel):
    status: Optional[StatusRemoveRegionResponseOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Region after the remove operation. The status is REMOVING when the asynchronous workflow is in
    progress. The Region record is deleted when the workflow completes."""


class RemoveRegionResponseDict(TypedDict):
    status: NotRequired[StatusRemoveRegionResponseOrStr]
