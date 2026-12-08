from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UniqueAttribute(SdkBaseModel):
    attribute_path: str = Field(alias="AttributePath")
    """A string representation of the path to a given attribute or sub-attribute. Supports JMESPath."""

    attribute_value: dict[str, Any] = Field(alias="AttributeValue")
    """The value of the attribute. This is a Document type. This type is not supported by Java V1, Go V1, and older
    versions of the CLI."""


class UniqueAttributeDict(TypedDict):
    attribute_path: str
    attribute_value: dict[str, Any]
