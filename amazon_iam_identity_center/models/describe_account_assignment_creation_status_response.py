from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_assignment_operation_status import AccountAssignmentOperationStatus, AccountAssignmentOperationStatusDict


class DescribeAccountAssignmentCreationStatusResponse(SdkBaseModel):
    account_assignment_creation_status: Optional[AccountAssignmentOperationStatus] = Field(
        default=UNSET, alias="AccountAssignmentCreationStatus"
    )


class DescribeAccountAssignmentCreationStatusResponseDict(TypedDict):
    account_assignment_creation_status: NotRequired[AccountAssignmentOperationStatusDict]
