from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_managed_policy_reference import CustomerManagedPolicyReference, CustomerManagedPolicyReferenceDict


class ListCustomerManagedPolicyReferencesInPermissionSetResponse(SdkBaseModel):
    customer_managed_policy_references: Optional[list[CustomerManagedPolicyReference]] = Field(
        default=UNSET, alias="CustomerManagedPolicyReferences"
    )
    """Specifies the names and paths of the customer managed policies that you have attached to your permission set."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListCustomerManagedPolicyReferencesInPermissionSetResponseDict(TypedDict):
    customer_managed_policy_references: NotRequired[list[CustomerManagedPolicyReferenceDict]]
    next_token: NotRequired[str]
