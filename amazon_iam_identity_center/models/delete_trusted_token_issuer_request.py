from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteTrustedTokenIssuerRequest(SdkBaseModel):
    trusted_token_issuer_arn: str = Field(alias="TrustedTokenIssuerArn")
    """Specifies the ARN of the trusted token issuer configuration to delete."""


class DeleteTrustedTokenIssuerRequestDict(TypedDict):
    trusted_token_issuer_arn: str
