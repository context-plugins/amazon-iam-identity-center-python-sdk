from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_variant_ehrwnr import StatusVariantEhrwnrOrStr
from .portal_options import PortalOptions, PortalOptionsDict


class DescribeApplicationResponse(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """Specifies the ARN of the application."""

    application_provider_arn: Optional[str] = Field(default=UNSET, alias="ApplicationProviderArn")
    """The ARN of the application provider under which the operation will run."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The application name."""

    application_account: Optional[str] = Field(default=UNSET, alias="ApplicationAccount")
    """The account ID."""

    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the IAM Identity Center application under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    identity_store_arn: Optional[str] = Field(default=UNSET, alias="IdentityStoreArn")
    """The ARN of the identity store that is connected to the instance of IAM Identity Center."""

    status: Optional[StatusVariantEhrwnrOrStr] = Field(default=UNSET, alias="Status")
    """Specifies whether the application is enabled or disabled."""

    portal_options: Optional[PortalOptions] = Field(default=UNSET, alias="PortalOptions")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date the application was created."""

    created_from: Optional[str] = Field(default=UNSET, alias="CreatedFrom")
    """The Amazon Web Services Region where the application was created in IAM Identity Center."""


class DescribeApplicationResponseDict(TypedDict):
    application_arn: NotRequired[str]
    application_provider_arn: NotRequired[str]
    name: NotRequired[str]
    application_account: NotRequired[str]
    instance_arn: NotRequired[str]
    identity_store_arn: NotRequired[str]
    status: NotRequired[StatusVariantEhrwnrOrStr]
    portal_options: NotRequired[PortalOptionsDict]
    description: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    created_from: NotRequired[str]
