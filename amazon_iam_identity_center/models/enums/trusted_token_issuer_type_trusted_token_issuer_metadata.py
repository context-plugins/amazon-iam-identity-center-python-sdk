from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustedTokenIssuerTypeTrustedTokenIssuerMetadata(str, Enum):
    """The type of trusted token issuer."""

    OIDC_JWT = "OIDC_JWT"

    __str__ = str.__str__


TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr: TypeAlias = Annotated[
    TrustedTokenIssuerTypeTrustedTokenIssuerMetadata | str,
    open_enum_validator(TrustedTokenIssuerTypeTrustedTokenIssuerMetadata),
]
