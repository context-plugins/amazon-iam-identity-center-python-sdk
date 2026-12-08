from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .grant import Grant, GrantDict


class GetApplicationGrantResponse(SdkBaseModel):
    grant: Grant = Field(alias="Grant")
    """Exactly one member is set."""


class GetApplicationGrantResponseDict(TypedDict):
    grant: GrantDict
