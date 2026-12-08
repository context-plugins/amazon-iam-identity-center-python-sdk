from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authorization_code_grant import AuthorizationCodeGrant, AuthorizationCodeGrantDict
from .jwt_bearer_grant import JwtBearerGrant, JwtBearerGrantDict


class Grant(SdkBaseModel):
    """Exactly one member is set."""

    authorization_code: Optional[AuthorizationCodeGrant] = Field(default=UNSET, alias="AuthorizationCode")
    jwt_bearer: Optional[JwtBearerGrant] = Field(default=UNSET, alias="JwtBearer")
    refresh_token: Optional[dict[str, Any]] = Field(default=UNSET, alias="RefreshToken")
    token_exchange: Optional[dict[str, Any]] = Field(default=UNSET, alias="TokenExchange")


class GrantDict(TypedDict):
    authorization_code: NotRequired[AuthorizationCodeGrantDict]
    jwt_bearer: NotRequired[JwtBearerGrantDict]
    refresh_token: NotRequired[dict[str, Any]]
    token_exchange: NotRequired[dict[str, Any]]
