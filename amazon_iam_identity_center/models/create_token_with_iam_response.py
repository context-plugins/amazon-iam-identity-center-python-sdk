from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .aws_additional_details import AwsAdditionalDetails, AwsAdditionalDetailsDict


class CreateTokenWithIamResponse(SdkBaseModel):
    access_token: Optional[str] = Field(default=UNSET, alias="accessToken")
    """A bearer token to access Amazon Web Services accounts and applications assigned to a user."""

    token_type: Optional[str] = Field(default=UNSET, alias="tokenType")
    """Used to notify the requester that the returned token is an access token. The supported token type is Bearer."""

    expires_in: Optional[int] = Field(default=UNSET, alias="expiresIn")
    """Indicates the time in seconds when an access token will expire."""

    refresh_token: Optional[str] = Field(default=UNSET, alias="refreshToken")
    """A token that, if present, can be used to refresh a previously issued access token that might have expired. For
    more information about the features and limitations of the current IAM Identity Center OIDC implementation, see
    Considerations for Using this Guide in the IAM Identity Center OIDC API Reference."""

    id_token: Optional[str] = Field(default=UNSET, alias="idToken")
    """A JSON Web Token (JWT) that identifies the user associated with the issued access token."""

    issued_token_type: Optional[str] = Field(default=UNSET, alias="issuedTokenType")
    """Indicates the type of tokens that are issued by IAM Identity Center. The following values are supported: * Access
    Token - urn:ietf:params:oauth:token-type:access_token * Refresh Token -
    urn:ietf:params:oauth:token-type:refresh_token"""

    scope: Optional[list[str]] = UNSET
    """The list of scopes for which authorization is granted. The access token that is issued is limited to the scopes
    that are granted."""

    aws_additional_details: Optional[AwsAdditionalDetails] = Field(default=UNSET, alias="awsAdditionalDetails")


class CreateTokenWithIamResponseDict(TypedDict):
    access_token: NotRequired[str]
    token_type: NotRequired[str]
    expires_in: NotRequired[int]
    refresh_token: NotRequired[str]
    id_token: NotRequired[str]
    issued_token_type: NotRequired[str]
    scope: NotRequired[list[str]]
    aws_additional_details: NotRequired[AwsAdditionalDetailsDict]
