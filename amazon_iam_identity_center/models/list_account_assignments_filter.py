from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListAccountAssignmentsFilter(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="AccountId")
    """The ID number of an Amazon Web Services account that filters the results in the response."""


class ListAccountAssignmentsFilterDict(TypedDict):
    account_id: NotRequired[str]
