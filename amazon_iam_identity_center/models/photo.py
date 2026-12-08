from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Photo(SdkBaseModel):
    value: str = Field(alias="Value")
    """The photo data or URL. Supported formats include jpg, jpeg, png, and gif. This field is required for all photo
    entries."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of photo. This field is optional and can be used to categorize different types of photos."""

    display: Optional[str] = Field(default=UNSET, alias="Display")
    """A human-readable description of the photo for display purposes. This optional field provides context about the
    photo."""

    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Specifies whether this is the user's primary photo. Default value is false. Only one photo can be designated as
    primary per user."""


class PhotoDict(TypedDict):
    value: str
    type_: NotRequired[str]
    display: NotRequired[str]
    primary: NotRequired[bool]
