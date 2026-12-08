from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permissions_boundary import PermissionsBoundary, PermissionsBoundaryDict


class GetPermissionsBoundaryForPermissionSetResponse(SdkBaseModel):
    permissions_boundary: Optional[PermissionsBoundary] = Field(default=UNSET, alias="PermissionsBoundary")


class GetPermissionsBoundaryForPermissionSetResponseDict(TypedDict):
    permissions_boundary: NotRequired[PermissionsBoundaryDict]
