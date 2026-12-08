from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApplicationAuthenticationMethodRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application."""

    authentication_method_type: Literal["IAM"] = Field(default="IAM", alias="AuthenticationMethodType")
    """Specifies the type of authentication method for which you want details."""


class GetApplicationAuthenticationMethodRequestDict(TypedDict):
    application_arn: str
    authentication_method_type: Literal["IAM"]
