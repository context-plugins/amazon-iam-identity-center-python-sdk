from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AccessControlAttributeValue(SdkBaseModel):
    source: list[str] = Field(alias="Source")
    """The identity source to use when mapping a specified attribute to IAM Identity Center."""


class AccessControlAttributeValueDict(TypedDict):
    source: list[str]
