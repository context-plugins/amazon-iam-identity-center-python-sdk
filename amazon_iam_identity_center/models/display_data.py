from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisplayData(SdkBaseModel):
    display_name: Optional[str] = Field(default=UNSET, alias="DisplayName")
    """The name of the application provider that appears in the portal."""

    icon_url: Optional[str] = Field(default=UNSET, alias="IconUrl")
    """A URL that points to an icon that represents the application provider."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the application provider that appears in the portal."""


class DisplayDataDict(TypedDict):
    display_name: NotRequired[str]
    icon_url: NotRequired[str]
    description: NotRequired[str]
