from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_control_attribute import AccessControlAttribute, AccessControlAttributeDict


class InstanceAccessControlAttributeConfiguration(SdkBaseModel):
    access_control_attributes: list[AccessControlAttribute] = Field(alias="AccessControlAttributes")
    """Lists the attributes that are configured for ABAC in the specified IAM Identity Center instance."""


class InstanceAccessControlAttributeConfigurationDict(TypedDict):
    access_control_attributes: list[AccessControlAttributeDict]
