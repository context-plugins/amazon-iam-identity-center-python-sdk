from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_assignment_operation_status import AccountAssignmentOperationStatus, AccountAssignmentOperationStatusDict


class DescribeAccountAssignmentDeletionStatusResponse(SdkBaseModel):
    account_assignment_deletion_status: Optional[AccountAssignmentOperationStatus] = Field(
        default=UNSET, alias="AccountAssignmentDeletionStatus"
    )


class DescribeAccountAssignmentDeletionStatusResponseDict(TypedDict):
    account_assignment_deletion_status: NotRequired[AccountAssignmentOperationStatusDict]
