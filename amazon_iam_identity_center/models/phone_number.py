from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PhoneNumber(SdkBaseModel):
    value: Optional[str] = Field(default=UNSET, alias="Value")
    """A string containing a phone number. For example, "8675309" or "+1 (800) 123-4567"."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """A string representing the type of a phone number. For example, "Mobile."
    """

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """A Boolean value representing whether this is the primary phone number for the associated resource."""


class PhoneNumberDict(TypedDict):
    value: NotRequired[str]
    type_: NotRequired[str]
    primary: NotRequired[bool]
