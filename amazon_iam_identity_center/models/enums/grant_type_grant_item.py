from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GrantTypeGrantItem(str, Enum):
    """The type of the selected grant."""

    AUTHORIZATION_CODE = "authorization_code"
    REFRESH_TOKEN = "refresh_token"
    URN_IETF_PARAMS_OAUTH_GRANT_TYPE_JWT_BEARER = "urn:ietf:params:oauth:grant-type:jwt-bearer"
    URN_IETF_PARAMS_OAUTH_GRANT_TYPE_TOKEN_EXCHANGE = "urn:ietf:params:oauth:grant-type:token-exchange"

    __str__ = str.__str__


GrantTypeGrantItemOrStr: TypeAlias = Annotated[GrantTypeGrantItem | str, open_enum_validator(GrantTypeGrantItem)]
