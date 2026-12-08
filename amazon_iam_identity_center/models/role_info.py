from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoleInfo(SdkBaseModel):
    role_name: Optional[str] = Field(default=UNSET, alias="roleName")
    """The friendly name of the role that is assigned to the user."""

    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The identifier of the AWS account assigned to the user."""


class RoleInfoDict(TypedDict):
    role_name: NotRequired[str]
    account_id: NotRequired[str]
