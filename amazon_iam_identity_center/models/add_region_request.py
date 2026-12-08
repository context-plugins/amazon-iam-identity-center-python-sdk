from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class AddRegionRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance to replicate to the target Region."""

    region_name: str = Field(alias="RegionName")
    """The name of the Amazon Web Services Region to add to the IAM Identity Center instance. The Region name must be
    1-32 characters long and follow the pattern of Amazon Web Services Region names (for example, us-east-1)."""


class AddRegionRequestDict(TypedDict):
    instance_arn: str
    region_name: str
