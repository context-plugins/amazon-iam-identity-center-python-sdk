from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_access_control_attribute_configuration import (
    InstanceAccessControlAttributeConfiguration,
    InstanceAccessControlAttributeConfigurationDict,
)


class UpdateInstanceAccessControlAttributeConfigurationRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""

    instance_access_control_attribute_configuration: InstanceAccessControlAttributeConfiguration = Field(
        alias="InstanceAccessControlAttributeConfiguration"
    )


class UpdateInstanceAccessControlAttributeConfigurationRequestDict(TypedDict):
    instance_arn: str
    instance_access_control_attribute_configuration: InstanceAccessControlAttributeConfigurationDict
