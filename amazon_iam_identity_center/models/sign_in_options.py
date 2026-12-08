from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin import OriginOrStr


class SignInOptions(SdkBaseModel):
    origin: OriginOrStr = Field(alias="Origin")
    """This determines how IAM Identity Center navigates the user to the target application. It can be one of the
    following values: APPLICATION: IAM Identity Center redirects the customer to the configured ApplicationUrl.
    IDENTITY_CENTER: IAM Identity Center uses SAML identity-provider initiated authentication to sign the customer
    directly into a SAML-based application."""

    application_url: Optional[str] = Field(default=UNSET, alias="ApplicationUrl")
    """The URL that accepts authentication requests for an application. This is a required parameter if the Origin
    parameter is APPLICATION."""


class SignInOptionsDict(TypedDict):
    origin: OriginOrStr
    application_url: NotRequired[str]
