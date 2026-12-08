from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trusted_token_issuer_update_configuration import (
    TrustedTokenIssuerUpdateConfiguration,
    TrustedTokenIssuerUpdateConfigurationDict,
)


class UpdateTrustedTokenIssuerRequest(SdkBaseModel):
    trusted_token_issuer_arn: str = Field(alias="TrustedTokenIssuerArn")
    """Specifies the ARN of the trusted token issuer configuration that you want to update."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the updated name to be applied to the trusted token issuer configuration."""

    trusted_token_issuer_configuration: Optional[TrustedTokenIssuerUpdateConfiguration] = Field(
        default=UNSET, alias="TrustedTokenIssuerConfiguration"
    )
    """Exactly one member is set."""


class UpdateTrustedTokenIssuerRequestDict(TypedDict):
    trusted_token_issuer_arn: str
    name: NotRequired[str]
    trusted_token_issuer_configuration: NotRequired[TrustedTokenIssuerUpdateConfigurationDict]
