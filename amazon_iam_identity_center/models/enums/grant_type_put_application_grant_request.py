from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypePutApplicationGrantRequest(str, Enum):
    """Specifies the type of grant to update."""

    AUTHORIZATION_CODE = "authorization_code"
    REFRESH_TOKEN = "refresh_token"
    URN_IETF_PARAMS_OAUTH_GRANT_TYPE_JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer"
    URN_IETF_PARAMS_OAUTH_GRANT_TYPE_TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"

    __str__ = str.__str__


GrantTypePutApplicationGrantRequestOrStr: TypeAlias = Annotated[
    GrantTypePutApplicationGrantRequest | str, open_enum_validator(GrantTypePutApplicationGrantRequest)
]
