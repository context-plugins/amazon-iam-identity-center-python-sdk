from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.visibility import VisibilityOrStr
from .sign_in_options import SignInOptions, SignInOptionsDict


class PortalOptions(SdkBaseModel):
    sign_in_options: Optional[SignInOptions] = Field(default=UNSET, alias="SignInOptions")
    visibility: Optional[VisibilityOrStr] = Field(default=UNSET, alias="Visibility")
    """Indicates whether this application is visible in the access portal."""


class PortalOptionsDict(TypedDict):
    sign_in_options: NotRequired[SignInOptionsDict]
    visibility: NotRequired[VisibilityOrStr]
