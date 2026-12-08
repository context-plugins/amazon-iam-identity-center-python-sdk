from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AwsAdditionalDetails(SdkBaseModel):
    identity_context: Optional[str] = Field(default=UNSET, alias="identityContext")
    """The trusted context assertion is signed and encrypted by STS. It provides access to sts:identity_context claim in
    the idToken without JWT parsing Identity context comprises information that Amazon Web Services services use to make
    authorization decisions when they receive requests."""


class AwsAdditionalDetailsDict(TypedDict):
    identity_context: NotRequired[str]
