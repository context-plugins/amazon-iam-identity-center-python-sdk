from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApplicationSessionConfigurationRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """The Amazon Resource Name (ARN) of the application for which to retrieve the session configuration."""


class GetApplicationSessionConfigurationRequestDict(TypedDict):
    application_arn: str
