from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UntagResourceRequest(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of the resource with the tags to be listed."""

    tag_keys: list[str] = Field(alias="TagKeys")
    """The keys of tags that are attached to the resource."""


class UntagResourceRequestDict(TypedDict):
    instance_arn: NotRequired[str]
    resource_arn: str
    tag_keys: list[str]
