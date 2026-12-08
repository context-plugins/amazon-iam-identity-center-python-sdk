from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission_set_provisioning_status_metadata import (
    PermissionSetProvisioningStatusMetadata,
    PermissionSetProvisioningStatusMetadataDict,
)


class ListPermissionSetProvisioningStatusResponse(SdkBaseModel):
    permission_sets_provisioning_status: Optional[list[PermissionSetProvisioningStatusMetadata]] = Field(
        default=UNSET, alias="PermissionSetsProvisioningStatus"
    )
    """The status object for the permission set provisioning operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListPermissionSetProvisioningStatusResponseDict(TypedDict):
    permission_sets_provisioning_status: NotRequired[list[PermissionSetProvisioningStatusMetadataDict]]
    next_token: NotRequired[str]
