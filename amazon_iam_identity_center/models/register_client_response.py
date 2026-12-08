from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RegisterClientResponse(SdkBaseModel):
    client_id: Optional[str] = Field(default=UNSET, alias="clientId")
    """The unique identifier string for each client. This client uses this identifier to get authenticated by the
    service in subsequent calls."""

    client_secret: Optional[str] = Field(default=UNSET, alias="clientSecret")
    """A secret string generated for the client. The client will use this string to get authenticated by the service in
    subsequent calls."""

    client_id_issued_at: Optional[int] = Field(default=UNSET, alias="clientIdIssuedAt")
    """Indicates the time at which the clientId and clientSecret were issued."""

    client_secret_expires_at: Optional[int] = Field(default=UNSET, alias="clientSecretExpiresAt")
    """Indicates the time at which the clientId and clientSecret will become invalid."""

    authorization_endpoint: Optional[str] = Field(default=UNSET, alias="authorizationEndpoint")
    """An endpoint that the client can use to request authorization."""

    token_endpoint: Optional[str] = Field(default=UNSET, alias="tokenEndpoint")
    """An endpoint that the client can use to create tokens."""


class RegisterClientResponseDict(TypedDict):
    client_id: NotRequired[str]
    client_secret: NotRequired[str]
    client_id_issued_at: NotRequired[int]
    client_secret_expires_at: NotRequired[int]
    authorization_endpoint: NotRequired[str]
    token_endpoint: NotRequired[str]
