from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeInstanceRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center under which the operation will run."""


class DescribeInstanceRequestDict(TypedDict):
    instance_arn: str
