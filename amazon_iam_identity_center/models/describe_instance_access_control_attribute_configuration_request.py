from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeInstanceAccessControlAttributeConfigurationRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""


class DescribeInstanceAccessControlAttributeConfigurationRequestDict(TypedDict):
    instance_arn: str
