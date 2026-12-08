from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AuthorizationCodeGrant(SdkBaseModel):
    redirect_uris: Optional[list[str]] = Field(default=UNSET, alias="RedirectUris")
    """A list of URIs that are valid locations to redirect a user's browser after the user is authorized. RedirectUris
    is required when the grant type is authorization_code."""


class AuthorizationCodeGrantDict(TypedDict):
    redirect_uris: NotRequired[list[str]]
