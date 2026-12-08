from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResourceServerScopeDetails(SdkBaseModel):
    long_description: Optional[str] = Field(default=UNSET, alias="LongDescription")
    """The description of an access scope for a resource server."""

    detailed_title: Optional[str] = Field(default=UNSET, alias="DetailedTitle")
    """The title of an access scope for a resource server."""


class ResourceServerScopeDetailsDict(TypedDict):
    long_description: NotRequired[str]
    detailed_title: NotRequired[str]
