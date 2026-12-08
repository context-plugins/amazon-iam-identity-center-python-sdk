from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.trusted_token_issuer_type_trusted_token_issuer_metadata import (
    TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr,
)


class TrustedTokenIssuerMetadata(SdkBaseModel):
    trusted_token_issuer_arn: Optional[str] = Field(default=UNSET, alias="TrustedTokenIssuerArn")
    """The ARN of the trusted token issuer configuration in the instance of IAM Identity Center."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the trusted token issuer configuration in the instance of IAM Identity Center."""

    trusted_token_issuer_type: Optional[TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr] = Field(
        default=UNSET, alias="TrustedTokenIssuerType"
    )
    """The type of trusted token issuer."""


class TrustedTokenIssuerMetadataDict(TypedDict):
    trusted_token_issuer_arn: NotRequired[str]
    name: NotRequired[str]
    trusted_token_issuer_type: NotRequired[TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr]
