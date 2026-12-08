from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission_set_provisioning_status import PermissionSetProvisioningStatus, PermissionSetProvisioningStatusDict


class ProvisionPermissionSetResponse(SdkBaseModel):
    permission_set_provisioning_status: Optional[PermissionSetProvisioningStatus] = Field(
        default=UNSET, alias="PermissionSetProvisioningStatus"
    )


class ProvisionPermissionSetResponseDict(TypedDict):
    permission_set_provisioning_status: NotRequired[PermissionSetProvisioningStatusDict]
