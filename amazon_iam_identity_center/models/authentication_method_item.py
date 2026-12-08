from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_method import AuthenticationMethod, AuthenticationMethodDict
from .enums.authentication_method_type import AuthenticationMethodTypeOrStr


class AuthenticationMethodItem(SdkBaseModel):
    authentication_method_type: Optional[AuthenticationMethodTypeOrStr] = Field(
        default=UNSET, alias="AuthenticationMethodType"
    )
    """The type of authentication that is used by this method."""

    authentication_method: Optional[AuthenticationMethod] = Field(default=UNSET, alias="AuthenticationMethod")
    """Exactly one member is set."""


class AuthenticationMethodItemDict(TypedDict):
    authentication_method_type: NotRequired[AuthenticationMethodTypeOrStr]
    authentication_method: NotRequired[AuthenticationMethodDict]
