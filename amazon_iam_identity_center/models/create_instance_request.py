from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class CreateInstanceRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the instance of IAM Identity Center."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you
    safely retry the request without accidentally performing the same operation a second time. Passing the same value to
    a later call to an operation requires that you also pass the same value for all other parameters. We recommend that
    you use a UUID type of value. If you don't provide this value, then Amazon Web Services generates a random one for
    you. If you retry the operation with the same ClientToken, but with different parameters, the retry fails with an
    IdempotentParameterMismatch"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Specifies tags to be attached to the instance of IAM Identity Center."""


class CreateInstanceRequestDict(TypedDict):
    name: NotRequired[str]
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
