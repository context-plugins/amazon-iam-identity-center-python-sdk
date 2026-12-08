from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .role_credentials import RoleCredentials, RoleCredentialsDict


class GetRoleCredentialsResponse(SdkBaseModel):
    role_credentials: Optional[RoleCredentials] = Field(default=UNSET, alias="roleCredentials")


class GetRoleCredentialsResponseDict(TypedDict):
    role_credentials: NotRequired[RoleCredentialsDict]
