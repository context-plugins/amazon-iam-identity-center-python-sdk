from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationAuthenticationMethodsRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the authentication methods you want to list."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specifies that you want to receive the next page of results. Valid only if you received a NextToken response in
    the previous request. If you did, it indicates that more output is available. Set this parameter to the value
    provided by the previous call's NextToken response to request the next page of results."""


class ListApplicationAuthenticationMethodsRequestDict(TypedDict):
    application_arn: str
    next_token: NotRequired[str]
