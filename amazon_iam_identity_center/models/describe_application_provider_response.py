from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .display_data import DisplayData, DisplayDataDict
from .enums.federation_protocol_describe_application_provider_response import (
    FederationProtocolDescribeApplicationProviderResponseOrStr,
)
from .resource_server_config import ResourceServerConfig, ResourceServerConfigDict


class DescribeApplicationProviderResponse(SdkBaseModel):
    application_provider_arn: str = Field(alias="ApplicationProviderArn")
    """The ARN of the application provider."""

    federation_protocol: Optional[FederationProtocolDescribeApplicationProviderResponseOrStr] = Field(
        default=UNSET, alias="FederationProtocol"
    )
    """The protocol used to federate to the application provider."""

    display_data: Optional[DisplayData] = Field(default=UNSET, alias="DisplayData")
    resource_server_config: Optional[ResourceServerConfig] = Field(default=UNSET, alias="ResourceServerConfig")


class DescribeApplicationProviderResponseDict(TypedDict):
    application_provider_arn: str
    federation_protocol: NotRequired[FederationProtocolDescribeApplicationProviderResponseOrStr]
    display_data: NotRequired[DisplayDataDict]
    resource_server_config: NotRequired[ResourceServerConfigDict]
