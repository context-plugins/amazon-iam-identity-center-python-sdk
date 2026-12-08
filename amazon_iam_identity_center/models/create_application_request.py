from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_ehrwnr import StatusVariantEhrwnrOrStr
from .portal_options import PortalOptions, PortalOptionsDict
from .tag_model import TagModel, TagModelDict


class CreateApplicationRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    application_provider_arn: str = Field(alias="ApplicationProviderArn")
    """The ARN of the application provider under which the operation will run."""

    name: str = Field(alias="Name")
    """The name of the ."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ."""

    portal_options: Optional[PortalOptions] = Field(default=UNSET, alias="PortalOptions")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Specifies tags to be attached to the application."""

    status: Optional[StatusVariantEhrwnrOrStr] = Field(default=UNSET, alias="Status")
    """Specifies whether the application is enabled or disabled."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you
    safely retry the request without accidentally performing the same operation a second time. Passing the same value to
    a later call to an operation requires that you also pass the same value for all other parameters. We recommend that
    you use a UUID type of value. If you don't provide this value, then Amazon Web Services generates a random one for
    you. If you retry the operation with the same ClientToken, but with different parameters, the retry fails with an
    IdempotentParameterMismatch"""


class CreateApplicationRequestDict(TypedDict):
    instance_arn: str
    application_provider_arn: str
    name: str
    description: NotRequired[str]
    portal_options: NotRequired[PortalOptionsDict]
    tags: NotRequired[list[TagModelDict]]
    status: NotRequired[StatusVariantEhrwnrOrStr]
    client_token: NotRequired[str]
