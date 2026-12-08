from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .authentication_method import AuthenticationMethod, AuthenticationMethodDict


class PutApplicationAuthenticationMethodRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the authentication method to add or update."""

    authentication_method_type: Literal["IAM"] = Field(default="IAM", alias="AuthenticationMethodType")
    """Specifies the type of the authentication method that you want to add or update."""

    authentication_method: AuthenticationMethod = Field(alias="AuthenticationMethod")
    """Exactly one member is set."""


class PutApplicationAuthenticationMethodRequestDict(TypedDict):
    application_arn: str
    authentication_method_type: Literal["IAM"]
    authentication_method: AuthenticationMethodDict
