from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScopeDetails(SdkBaseModel):
    scope: str = Field(alias="Scope")
    """The name of the access scope."""

    authorized_targets: Optional[list[str]] = Field(default=UNSET, alias="AuthorizedTargets")
    """An array list of ARNs of applications."""


class ScopeDetailsDict(TypedDict):
    scope: str
    authorized_targets: NotRequired[list[str]]
