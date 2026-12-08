from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PutApplicationAccessScopeRequest(SdkBaseModel):
    scope: str = Field(alias="Scope")
    """Specifies the name of the access scope to be associated with the specified targets."""

    authorized_targets: Optional[list[str]] = Field(default=UNSET, alias="AuthorizedTargets")
    """Specifies an array list of ARNs that represent the authorized targets for this access scope."""

    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the access scope with the targets to add or update."""


class PutApplicationAccessScopeRequestDict(TypedDict):
    scope: str
    authorized_targets: NotRequired[list[str]]
    application_arn: str
