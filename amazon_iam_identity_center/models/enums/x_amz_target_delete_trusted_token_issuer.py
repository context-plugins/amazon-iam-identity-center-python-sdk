from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteTrustedTokenIssuer(str, Enum):
    SWB_EXTERNAL_SERVICE_DELETE_TRUSTED_TOKEN_ISSUER = "SWBExternalService.DeleteTrustedTokenIssuer"

    __str__ = str.__str__


XAmzTargetDeleteTrustedTokenIssuerOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteTrustedTokenIssuer | str, open_enum_validator(XAmzTargetDeleteTrustedTokenIssuer)
]
