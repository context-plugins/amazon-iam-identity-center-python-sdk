from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListTrustedTokenIssuers(str, Enum):
    SWB_EXTERNAL_SERVICE_LIST_TRUSTED_TOKEN_ISSUERS = "SWBExternalService.ListTrustedTokenIssuers"

    __str__ = str.__str__


XAmzTargetListTrustedTokenIssuersOrStr: TypeAlias = Annotated[
    XAmzTargetListTrustedTokenIssuers | str, open_enum_validator(XAmzTargetListTrustedTokenIssuers)
]
