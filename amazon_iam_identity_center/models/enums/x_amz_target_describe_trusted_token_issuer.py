from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeTrustedTokenIssuer(str, Enum):
    SWB_EXTERNAL_SERVICE_DESCRIBE_TRUSTED_TOKEN_ISSUER = "SWBExternalService.DescribeTrustedTokenIssuer"

    __str__ = str.__str__


XAmzTargetDescribeTrustedTokenIssuerOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeTrustedTokenIssuer | str, open_enum_validator(XAmzTargetDescribeTrustedTokenIssuer)
]
