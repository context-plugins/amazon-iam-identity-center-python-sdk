from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomerManagedPolicyReference(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the IAM policy that you have configured in each account where you want to deploy your permission
    set."""

    path: Optional[str] = Field(default=UNSET, alias="Path")
    """The path to the IAM policy that you have configured in each account where you want to deploy your permission set.
    The default is /. For more information, see Friendly names and paths in the IAM User Guide."""


class CustomerManagedPolicyReferenceDict(TypedDict):
    name: str
    path: NotRequired[str]
