from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .trusted_token_issuer_metadata import TrustedTokenIssuerMetadata, TrustedTokenIssuerMetadataDict


class ListTrustedTokenIssuersResponse(SdkBaseModel):
    trusted_token_issuers: Optional[list[TrustedTokenIssuerMetadata]] = Field(
        default=UNSET, alias="TrustedTokenIssuers"
    )
    """An array list of the trusted token issuer configurations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListTrustedTokenIssuersResponseDict(TypedDict):
    trusted_token_issuers: NotRequired[list[TrustedTokenIssuerMetadataDict]]
    next_token: NotRequired[str]
