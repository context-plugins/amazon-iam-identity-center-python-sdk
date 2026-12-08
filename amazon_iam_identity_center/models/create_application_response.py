from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateApplicationResponse(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """Specifies the ARN of the application."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    identity_store_arn: Optional[str] = Field(default=UNSET, alias="IdentityStoreArn")
    """The ARN of the identity store that is connected to the instance of IAM Identity Center."""


class CreateApplicationResponseDict(TypedDict):
    application_arn: NotRequired[str]
    instance_arn: NotRequired[str]
    identity_store_arn: NotRequired[str]
