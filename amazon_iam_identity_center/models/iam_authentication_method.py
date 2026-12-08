from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class IamAuthenticationMethod(SdkBaseModel):
    actor_policy: dict[str, Any] = Field(alias="ActorPolicy")
    """An IAM policy document in JSON."""


class IamAuthenticationMethodDict(TypedDict):
    actor_policy: dict[str, Any]
