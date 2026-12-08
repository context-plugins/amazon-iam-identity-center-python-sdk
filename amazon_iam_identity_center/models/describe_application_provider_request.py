from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeApplicationProviderRequest(SdkBaseModel):
    application_provider_arn: str = Field(alias="ApplicationProviderArn")
    """Specifies the ARN of the application provider for which you want details."""


class DescribeApplicationProviderRequestDict(TypedDict):
    application_provider_arn: str
