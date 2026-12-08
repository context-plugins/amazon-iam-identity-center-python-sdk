from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Role(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A string containing a role name. For example, "Researcher."
    """

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """A string representing the type of role. For example, "Work."
    """

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """A Boolean value representing whether this is the primary role for the associated resource."""


class RoleDict(TypedDict):
    value: NotRequired[str]
    type_: NotRequired[str]
    primary: NotRequired[bool]
