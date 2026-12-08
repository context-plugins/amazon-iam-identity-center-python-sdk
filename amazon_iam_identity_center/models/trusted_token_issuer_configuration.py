from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .oidc_jwt_configuration import OidcJwtConfiguration, OidcJwtConfigurationDict


class TrustedTokenIssuerConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    oidc_jwt_configuration: Optional[OidcJwtConfiguration] = Field(default=UNSET, alias="OidcJwtConfiguration")


class TrustedTokenIssuerConfigurationDict(TypedDict):
    oidc_jwt_configuration: NotRequired[OidcJwtConfigurationDict]
