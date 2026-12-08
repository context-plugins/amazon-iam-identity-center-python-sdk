from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .iam_authentication_method import IamAuthenticationMethod, IamAuthenticationMethodDict


class AuthenticationMethod(SdkBaseModel):
    """Exactly one member is set."""

    iam: Optional[IamAuthenticationMethod] = Field(default=UNSET, alias="Iam")


class AuthenticationMethodDict(TypedDict):
    iam: NotRequired[IamAuthenticationMethodDict]
