from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Email(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A string containing an email address. For example, "johndoe@amazon.com."
    """

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """A string representing the type of address. For example, "Work."
    """

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """A Boolean value representing whether this is the primary email address for the associated resource."""


class EmailDict(TypedDict):
    value: NotRequired[str]
    type_: NotRequired[str]
    primary: NotRequired[bool]
