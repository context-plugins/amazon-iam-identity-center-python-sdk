from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_describe_instance_access_control_attribute_configuration_response import (
    StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr,
)
from .instance_access_control_attribute_configuration import (
    InstanceAccessControlAttributeConfiguration,
    InstanceAccessControlAttributeConfigurationDict,
)


class DescribeInstanceAccessControlAttributeConfigurationResponse(SdkBaseModel):
    status: Optional[StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr] = Field(
        default=UNSET, alias="Status"
    )
    """The status of the attribute configuration process."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Provides more details about the current status of the specified attribute."""

    instance_access_control_attribute_configuration: Optional[InstanceAccessControlAttributeConfiguration] = Field(
        default=UNSET, alias="InstanceAccessControlAttributeConfiguration"
    )


class DescribeInstanceAccessControlAttributeConfigurationResponseDict(TypedDict):
    status: NotRequired[StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr]
    status_reason: NotRequired[str]
    instance_access_control_attribute_configuration: NotRequired[InstanceAccessControlAttributeConfigurationDict]
