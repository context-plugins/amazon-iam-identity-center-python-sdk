from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateTokenResponse(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """A bearer token to access Amazon Web Services accounts and applications assigned to a user."""

    token_type: Optional[str] = Field(default=UNSET, alias="tokenType")
    """Used to notify the client that the returned token is an access token. The supported token type is Bearer."""

    expires_in: Optional[int] = Field(default=UNSET, alias="expiresIn")
    """Indicates the time in seconds when an access token will expire."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """A token that, if present, can be used to refresh a previously issued access token that might have expired. For
    more information about the features and limitations of the current IAM Identity Center OIDC implementation, see
    Considerations for Using this Guide in the IAM Identity Center OIDC API Reference."""

    id_token: Optional[str] = Field(default=UNSET, alias="idToken")
    """The idToken is not implemented or supported. For more information about the features and limitations of the
    current IAM Identity Center OIDC implementation, see Considerations for Using this Guide in the IAM Identity Center
    OIDC API Reference. A JSON Web Token (JWT) that identifies who is associated with the issued access token."""


class CreateTokenResponseDict(TypedDict):
    access_token: NotRequired[str]
    token_type: NotRequired[str]
    expires_in: NotRequired[int]
    refresh_token: NotRequired[str]
    id_token: NotRequired[str]
