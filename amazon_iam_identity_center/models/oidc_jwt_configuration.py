from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class OidcJwtConfiguration(SdkBaseModel):
    issuer_url: str = Field(alias="IssuerUrl")
    """The URL that IAM Identity Center uses for OpenID Discovery. OpenID Discovery is used to obtain the information
    required to verify the tokens that the trusted token issuer generates."""

    claim_attribute_path: str = Field(alias="ClaimAttributePath")
    """The path of the source attribute in the JWT from the trusted token issuer. The attribute mapped by this JMESPath
    expression is compared against the attribute mapped by IdentityStoreAttributePath when a trusted token issuer token
    is exchanged for an IAM Identity Center token."""

    identity_store_attribute_path: str = Field(alias="IdentityStoreAttributePath")
    """The path of the destination attribute in a JWT from IAM Identity Center. The attribute mapped by this JMESPath
    expression is compared against the attribute mapped by ClaimAttributePath when a trusted token issuer token is
    exchanged for an IAM Identity Center token."""

    jwks_retrieval_option: Literal["OPEN_ID_DISCOVERY"] = Field(
        default="OPEN_ID_DISCOVERY", alias="JwksRetrievalOption"
    )
    """The method that the trusted token issuer can use to retrieve the JSON Web Key Set used to verify a JWT."""


class OidcJwtConfigurationDict(TypedDict):
    issuer_url: str
    claim_attribute_path: str
    identity_store_attribute_path: str
    jwks_retrieval_option: Literal["OPEN_ID_DISCOVERY"]
