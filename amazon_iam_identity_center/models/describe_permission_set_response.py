from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .permission_set import PermissionSet, PermissionSetDict


class DescribePermissionSetResponse(SdkBaseModel):
    permission_set: Optional[PermissionSet] = Field(default=UNSET, alias="PermissionSet")


class DescribePermissionSetResponseDict(TypedDict):
    permission_set: NotRequired[PermissionSetDict]
