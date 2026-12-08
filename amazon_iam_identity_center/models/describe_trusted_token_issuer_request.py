from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DescribeTrustedTokenIssuerRequest(SdkBaseModel):
    trusted_token_issuer_arn: str = Field(alias="TrustedTokenIssuerArn")
    """Specifies the ARN of the trusted token issuer configuration that you want details about."""


class DescribeTrustedTokenIssuerRequestDict(TypedDict):
    trusted_token_issuer_arn: str
