from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_operation_status_filter import StatusOperationStatusFilterOrStr


class OperationStatusFilter(SdkBaseModel):
    status: Optional[StatusOperationStatusFilterOrStr] = Field(default=UNSET, alias="Status")
    """Filters the list operations result based on the status attribute."""


class OperationStatusFilterDict(TypedDict):
    status: NotRequired[StatusOperationStatusFilterOrStr]
