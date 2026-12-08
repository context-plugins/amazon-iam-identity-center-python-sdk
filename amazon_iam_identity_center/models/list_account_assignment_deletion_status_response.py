from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_assignment_operation_status_metadata import (
    AccountAssignmentOperationStatusMetadata,
    AccountAssignmentOperationStatusMetadataDict,
)


class ListAccountAssignmentDeletionStatusResponse(SdkBaseModel):
    account_assignments_deletion_status: Optional[list[AccountAssignmentOperationStatusMetadata]] = Field(
        default=UNSET, alias="AccountAssignmentsDeletionStatus"
    )
    """The status object for the account assignment deletion operation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListAccountAssignmentDeletionStatusResponseDict(TypedDict):
    account_assignments_deletion_status: NotRequired[list[AccountAssignmentOperationStatusMetadataDict]]
    next_token: NotRequired[str]
