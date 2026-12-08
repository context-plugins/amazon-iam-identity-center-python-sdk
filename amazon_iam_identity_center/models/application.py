from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr
from .portal_options import PortalOptions, PortalOptionsDict


class Application(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The ARN of the application."""

    application_provider_arn: Optional[str] = Field(default=UNSET, alias="ApplicationProviderArn")
    """The ARN of the application provider for this application."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the application."""

    application_account: Optional[str] = Field(default=UNSET, alias="ApplicationAccount")
    """The Amazon Web Services account ID number of the application."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center that is configured with this application."""

    identity_store_arn: Optional[str] = Field(default=UNSET, alias="IdentityStoreArn")
    """The ARN of the identity store that is connected to the instance of IAM Identity Center."""

    status: Optional[StatusOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the application in this instance of IAM Identity Center."""

    portal_options: Optional[PortalOptions] = Field(default=UNSET, alias="PortalOptions")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the application."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date and time when the application was originally created."""

    created_from: Optional[str] = Field(default=UNSET, alias="CreatedFrom")
    """The Amazon Web Services Region where the application was created in IAM Identity Center."""


class ApplicationDict(TypedDict):
    application_arn: NotRequired[str]
    application_provider_arn: NotRequired[str]
    name: NotRequired[str]
    application_account: NotRequired[str]
    instance_arn: NotRequired[str]
    identity_store_arn: NotRequired[str]
    status: NotRequired[StatusOrStr]
    portal_options: NotRequired[PortalOptionsDict]
    description: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    created_from: NotRequired[str]
