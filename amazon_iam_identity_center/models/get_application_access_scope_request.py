from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApplicationAccessScopeRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the access scope that you want to retrieve."""

    scope: str = Field(alias="Scope")
    """Specifies the name of the access scope for which you want the authorized targets."""


class GetApplicationAccessScopeRequestDict(TypedDict):
    application_arn: str
    scope: str
