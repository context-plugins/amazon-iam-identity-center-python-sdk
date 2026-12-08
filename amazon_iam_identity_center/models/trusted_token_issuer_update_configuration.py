from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .oidc_jwt_update_configuration import OidcJwtUpdateConfiguration, OidcJwtUpdateConfigurationDict


class TrustedTokenIssuerUpdateConfiguration(SdkBaseModel):
    """Exactly one member is set."""

    oidc_jwt_configuration: Optional[OidcJwtUpdateConfiguration] = Field(default=UNSET, alias="OidcJwtConfiguration")


class TrustedTokenIssuerUpdateConfigurationDict(TypedDict):
    oidc_jwt_configuration: NotRequired[OidcJwtUpdateConfigurationDict]
