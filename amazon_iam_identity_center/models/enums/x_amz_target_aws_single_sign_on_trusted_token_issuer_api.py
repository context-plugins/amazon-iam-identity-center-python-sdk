from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi(str, Enum):
    SWB_EXTERNAL_SERVICE_CREATE_TRUSTED_TOKEN_ISSUER = "SWBExternalService.CreateTrustedTokenIssuer"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi),
]
