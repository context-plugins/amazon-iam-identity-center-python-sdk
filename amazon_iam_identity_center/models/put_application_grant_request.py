from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.grant_type_put_application_grant_request import GrantTypePutApplicationGrantRequestOrStr
from .grant import Grant, GrantDict


class PutApplicationGrantRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application to update."""

    grant_type: GrantTypePutApplicationGrantRequestOrStr = Field(alias="GrantType")
    """Specifies the type of grant to update."""

    grant: Grant = Field(alias="Grant")
    """Exactly one member is set."""


class PutApplicationGrantRequestDict(TypedDict):
    application_arn: str
    grant_type: GrantTypePutApplicationGrantRequestOrStr
    grant: GrantDict
