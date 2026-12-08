from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteInstanceAccessControlAttributeConfigurationRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed."""


class DeleteInstanceAccessControlAttributeConfigurationRequestDict(TypedDict):
    instance_arn: str
