from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTrustedTokenIssuerResponse(SdkBaseModel):
    trusted_token_issuer_arn: Optional[str] = Field(default=UNSET, alias="TrustedTokenIssuerArn")
    """The ARN of the new trusted token issuer configuration."""


class CreateTrustedTokenIssuerResponseDict(TypedDict):
    trusted_token_issuer_arn: NotRequired[str]
