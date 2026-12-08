from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trusted_token_issuer_type import TrustedTokenIssuerTypeOrStr
from .trusted_token_issuer_configuration import TrustedTokenIssuerConfiguration, TrustedTokenIssuerConfigurationDict


class DescribeTrustedTokenIssuerResponse(SdkBaseModel):
    trusted_token_issuer_arn: Optional[str] = Field(default=UNSET, alias="TrustedTokenIssuerArn")
    """The ARN of the trusted token issuer configuration."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the trusted token issuer configuration."""

    trusted_token_issuer_type: Optional[TrustedTokenIssuerTypeOrStr] = Field(
        default=UNSET, alias="TrustedTokenIssuerType"
    )
    """The type of the trusted token issuer."""

    trusted_token_issuer_configuration: Optional[TrustedTokenIssuerConfiguration] = Field(
        default=UNSET, alias="TrustedTokenIssuerConfiguration"
    )
    """Exactly one member is set."""


class DescribeTrustedTokenIssuerResponseDict(TypedDict):
    trusted_token_issuer_arn: NotRequired[str]
    name: NotRequired[str]
    trusted_token_issuer_type: NotRequired[TrustedTokenIssuerTypeOrStr]
    trusted_token_issuer_configuration: NotRequired[TrustedTokenIssuerConfigurationDict]
