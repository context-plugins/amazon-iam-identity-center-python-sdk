from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateTrustedTokenIssuer(str, Enum):
    SWB_EXTERNAL_SERVICE_UPDATE_TRUSTED_TOKEN_ISSUER = "SWBExternalService.UpdateTrustedTokenIssuer"

    __str__ = str.__str__


XAmzTargetUpdateTrustedTokenIssuerOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateTrustedTokenIssuer | str, open_enum_validator(XAmzTargetUpdateTrustedTokenIssuer)
]
