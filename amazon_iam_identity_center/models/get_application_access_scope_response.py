from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetApplicationAccessScopeResponse(SdkBaseModel):
    scope: str = Field(alias="Scope")
    """The name of the access scope that can be used with the authorized targets."""

    authorized_targets: Optional[list[str]] = Field(default=UNSET, alias="AuthorizedTargets")
    """An array of authorized targets associated with this access scope."""


class GetApplicationAccessScopeResponseDict(TypedDict):
    scope: str
    authorized_targets: NotRequired[list[str]]
