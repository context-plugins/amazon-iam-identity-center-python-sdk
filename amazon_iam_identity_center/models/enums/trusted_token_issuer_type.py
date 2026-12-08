from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrustedTokenIssuerType(str, Enum):
    """The type of the trusted token issuer."""

    OIDC_JWT = "OIDC_JWT"

    __str__ = str.__str__


TrustedTokenIssuerTypeOrStr: TypeAlias = Annotated[
    TrustedTokenIssuerType | str, open_enum_validator(TrustedTokenIssuerType)
]
