from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_method import AuthenticationMethod, AuthenticationMethodDict


class GetApplicationAuthenticationMethodResponse(SdkBaseModel):
    authentication_method: Optional[AuthenticationMethod] = Field(default=UNSET, alias="AuthenticationMethod")
    """Exactly one member is set."""


class GetApplicationAuthenticationMethodResponseDict(TypedDict):
    authentication_method: NotRequired[AuthenticationMethodDict]
