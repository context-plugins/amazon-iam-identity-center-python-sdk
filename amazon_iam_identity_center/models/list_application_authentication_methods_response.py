from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_method_item import AuthenticationMethodItem, AuthenticationMethodItemDict


class ListApplicationAuthenticationMethodsResponse(SdkBaseModel):
    authentication_methods: Optional[list[AuthenticationMethodItem]] = Field(
        default=UNSET, alias="AuthenticationMethods"
    )
    """An array list of authentication methods for the specified application."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationAuthenticationMethodsResponseDict(TypedDict):
    authentication_methods: NotRequired[list[AuthenticationMethodItemDict]]
    next_token: NotRequired[str]
