from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApplicationAuthenticationMethodRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the authentication method to delete."""

    authentication_method_type: Literal["IAM"] = Field(default="IAM", alias="AuthenticationMethodType")
    """Specifies the authentication method type to delete from the application."""


class DeleteApplicationAuthenticationMethodRequestDict(TypedDict):
    application_arn: str
    authentication_method_type: Literal["IAM"]
