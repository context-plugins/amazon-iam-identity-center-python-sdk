from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attached_managed_policy import AttachedManagedPolicy, AttachedManagedPolicyDict


class ListManagedPoliciesInPermissionSetResponse(SdkBaseModel):
    attached_managed_policies: Optional[list[AttachedManagedPolicy]] = Field(
        default=UNSET, alias="AttachedManagedPolicies"
    )
    """An array of the AttachedManagedPolicy data type object."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListManagedPoliciesInPermissionSetResponseDict(TypedDict):
    attached_managed_policies: NotRequired[list[AttachedManagedPolicyDict]]
    next_token: NotRequired[str]
