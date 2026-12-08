from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .sign_in_options import SignInOptions, SignInOptionsDict


class UpdateApplicationPortalOptions(SdkBaseModel):
    sign_in_options: Optional[SignInOptions] = Field(default=UNSET, alias="SignInOptions")


class UpdateApplicationPortalOptionsDict(TypedDict):
    sign_in_options: NotRequired[SignInOptionsDict]
