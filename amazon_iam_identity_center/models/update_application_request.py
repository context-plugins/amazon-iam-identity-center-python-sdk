from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_ehrwnr import StatusVariantEhrwnrOrStr
from .update_application_portal_options import UpdateApplicationPortalOptions, UpdateApplicationPortalOptionsDict


class UpdateApplicationRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the updated name for the application."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the ."""

    status: Optional[StatusVariantEhrwnrOrStr] = Field(default=UNSET, alias="Status")
    """Specifies whether the application is enabled or disabled."""

    portal_options: Optional[UpdateApplicationPortalOptions] = Field(default=UNSET, alias="PortalOptions")


class UpdateApplicationRequestDict(TypedDict):
    application_arn: str
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusVariantEhrwnrOrStr]
    portal_options: NotRequired[UpdateApplicationPortalOptionsDict]
