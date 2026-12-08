from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class TagResourceRequest(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the IAM Identity Center instance under which the operation will be executed. For more information
    about ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services
    General Reference."""

    resource_arn: str = Field(alias="ResourceArn")
    """The ARN of the resource with the tags to be listed."""

    tags: list[TagModel] = Field(alias="Tags")
    """A set of key-value pairs that are used to manage the resource."""


class TagResourceRequestDict(TypedDict):
    instance_arn: NotRequired[str]
    resource_arn: str
    tags: list[TagModelDict]
