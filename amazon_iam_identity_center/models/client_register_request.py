from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientRegisterRequest(SdkBaseModel):
    client_name: str = Field(alias="clientName")
    """The friendly name of the client."""

    client_type: str = Field(alias="clientType")
    """The type of client. The service supports only public as a client type. Anything other than public will be
    rejected by the service."""

    scopes: Optional[list[str]] = UNSET
    """The list of scopes that are defined by the client. Upon authorization, this list is used to restrict permissions
    when granting an access token."""

    redirect_uris: Optional[list[str]] = Field(default=UNSET, alias="redirectUris")
    """The list of redirect URI that are defined by the client. At completion of authorization, this list is used to
    restrict what locations the user agent can be redirected back to."""

    grant_types: Optional[list[str]] = Field(default=UNSET, alias="grantTypes")
    """The list of OAuth 2.0 grant types that are defined by the client. This list is used to restrict the token
    granting flows available to the client. Supports the following OAuth 2.0 grant types: Authorization Code, Device
    Code, and Refresh Token. * Authorization Code - authorization_code * Device Code -
    urn:ietf:params:oauth:grant-type:device_code * Refresh Token - refresh_token"""

    issuer_url: Optional[str] = Field(default=UNSET, alias="issuerUrl")
    """The IAM Identity Center Issuer URL associated with an instance of IAM Identity Center. This value is needed for
    user access to resources through the client."""

    entitled_application_arn: Optional[str] = Field(default=UNSET, alias="entitledApplicationArn")
    """This IAM Identity Center application ARN is used to define administrator-managed configuration for public client
    access to resources. At authorization, the scopes, grants, and redirect URI available to this client will be
    restricted by this application resource."""


class ClientRegisterRequestDict(TypedDict):
    client_name: str
    client_type: str
    scopes: NotRequired[list[str]]
    redirect_uris: NotRequired[list[str]]
    grant_types: NotRequired[list[str]]
    issuer_url: NotRequired[str]
    entitled_application_arn: NotRequired[str]
