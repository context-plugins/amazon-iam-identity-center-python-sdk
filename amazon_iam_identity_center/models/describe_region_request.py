from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeRegionRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance."""

    region_name: str = Field(alias="RegionName")
    """The name of the Amazon Web Services Region to retrieve information about. The Region name must be 1-32 characters
    long and follow the pattern of Amazon Web Services Region names (for example, us-east-1)."""


class DescribeRegionRequestDict(TypedDict):
    instance_arn: str
    region_name: str
