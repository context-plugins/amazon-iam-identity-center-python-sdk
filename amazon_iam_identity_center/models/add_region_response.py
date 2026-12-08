from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_aws_single_sign_on_region_api import StatusAwsSingleSignOnRegionApiOrStr


class AddRegionResponse(SdkBaseModel):
    status: Optional[StatusAwsSingleSignOnRegionApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the Region after the Add operation. The status is ADDING when the asynchronous workflow is in
    progress and changes to ACTIVE when complete."""


class AddRegionResponseDict(TypedDict):
    status: NotRequired[StatusAwsSingleSignOnRegionApiOrStr]
