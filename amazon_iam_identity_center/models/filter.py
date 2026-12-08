from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class Filter(SdkBaseModel):
    attribute_path: str = Field(alias="AttributePath")
    """The attribute path that is used to specify which attribute name to search. Length limit is 255 characters. For
    example, UserName is a valid attribute path for the ListUsers API, and DisplayName is a valid attribute path for the
    ListGroups API."""

    attribute_value: str = Field(alias="AttributeValue")
    """Represents the data for an attribute. Each attribute value is described as a name-value pair."""


class FilterDict(TypedDict):
    attribute_path: str
    attribute_value: str
