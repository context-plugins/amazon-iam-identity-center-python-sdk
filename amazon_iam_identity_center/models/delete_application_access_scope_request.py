from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeleteApplicationAccessScopeRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the access scope to delete."""

    scope: str = Field(alias="Scope")
    """Specifies the name of the access scope to remove from the application."""


class DeleteApplicationAccessScopeRequestDict(TypedDict):
    application_arn: str
    scope: str
