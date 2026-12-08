from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_control_attribute_value import AccessControlAttributeValue, AccessControlAttributeValueDict


class AccessControlAttribute(SdkBaseModel):
    key: str = Field(alias="Key")
    """The name of the attribute associated with your identities in your identity source. This is used to map a
    specified attribute in your identity source with an attribute in IAM Identity Center."""

    value: AccessControlAttributeValue = Field(alias="Value")


class AccessControlAttributeDict(TypedDict):
    key: str
    value: AccessControlAttributeValueDict
