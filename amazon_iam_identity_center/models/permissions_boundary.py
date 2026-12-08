from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .customer_managed_policy_reference import CustomerManagedPolicyReference, CustomerManagedPolicyReferenceDict


class PermissionsBoundary(SdkBaseModel):
    customer_managed_policy_reference: Optional[CustomerManagedPolicyReference] = Field(
        default=UNSET, alias="CustomerManagedPolicyReference"
    )
    managed_policy_arn: Optional[str] = Field(default=UNSET, alias="ManagedPolicyArn")
    """The Amazon Web Services managed policy ARN that you want to attach to a permission set as a permissions
    boundary."""


class PermissionsBoundaryDict(TypedDict):
    customer_managed_policy_reference: NotRequired[CustomerManagedPolicyReferenceDict]
    managed_policy_arn: NotRequired[str]
