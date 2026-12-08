from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.grant_type_get_application_grant_request import GrantTypeGetApplicationGrantRequestOrStr


class GetApplicationGrantRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application that contains the grant."""

    grant_type: GrantTypeGetApplicationGrantRequestOrStr = Field(alias="GrantType")
    """Specifies the type of grant."""


class GetApplicationGrantRequestDict(TypedDict):
    application_arn: str
    grant_type: GrantTypeGetApplicationGrantRequestOrStr
