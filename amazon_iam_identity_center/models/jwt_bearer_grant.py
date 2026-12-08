from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorized_token_issuer import AuthorizedTokenIssuer, AuthorizedTokenIssuerDict


class JwtBearerGrant(SdkBaseModel):
    authorized_token_issuers: Optional[list[AuthorizedTokenIssuer]] = Field(
        default=UNSET, alias="AuthorizedTokenIssuers"
    )
    """A list of allowed token issuers trusted by the Identity Center instances for this application.
    AuthorizedTokenIssuers is required when the grant type is JwtBearerGrant."""


class JwtBearerGrantDict(TypedDict):
    authorized_token_issuers: NotRequired[list[AuthorizedTokenIssuerDict]]
