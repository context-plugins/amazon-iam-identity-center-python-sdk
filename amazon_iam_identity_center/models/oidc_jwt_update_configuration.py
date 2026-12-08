from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.jwks_retrieval_option import JwksRetrievalOptionOrStr


class OidcJwtUpdateConfiguration(SdkBaseModel):
    claim_attribute_path: Optional[str] = Field(default=UNSET, alias="ClaimAttributePath")
    """The path of the source attribute in the JWT from the trusted token issuer. The attribute mapped by this JMESPath
    expression is compared against the attribute mapped by IdentityStoreAttributePath when a trusted token issuer token
    is exchanged for an IAM Identity Center token."""

    identity_store_attribute_path: Optional[str] = Field(default=UNSET, alias="IdentityStoreAttributePath")
    """The path of the destination attribute in a JWT from IAM Identity Center. The attribute mapped by this JMESPath
    expression is compared against the attribute mapped by ClaimAttributePath when a trusted token issuer token is
    exchanged for an IAM Identity Center token."""

    jwks_retrieval_option: Optional[JwksRetrievalOptionOrStr] = Field(default=UNSET, alias="JwksRetrievalOption")
    """The method that the trusted token issuer can use to retrieve the JSON Web Key Set used to verify a JWT."""


class OidcJwtUpdateConfigurationDict(TypedDict):
    claim_attribute_path: NotRequired[str]
    identity_store_attribute_path: NotRequired[str]
    jwks_retrieval_option: NotRequired[JwksRetrievalOptionOrStr]
