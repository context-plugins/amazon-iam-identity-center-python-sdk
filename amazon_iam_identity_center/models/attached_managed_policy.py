from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AttachedManagedPolicy(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Amazon Web Services managed policy."""

    arn: Optional[str] = Field(default=UNSET, alias="Arn")
    """The ARN of the Amazon Web Services managed policy. For more information about ARNs, see Amazon Resource Names
    (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""


class AttachedManagedPolicyDict(TypedDict):
    name: NotRequired[str]
    arn: NotRequired[str]
