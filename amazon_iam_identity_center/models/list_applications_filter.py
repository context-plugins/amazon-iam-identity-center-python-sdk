from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationsFilter(SdkBaseModel):
    application_account: Optional[str] = Field(default=UNSET, alias="ApplicationAccount")
    """An Amazon Web Services account ID number that filters the results in the response."""

    application_provider: Optional[str] = Field(default=UNSET, alias="ApplicationProvider")
    """The ARN of an application provider that can filter the results in the response."""


class ListApplicationsFilterDict(TypedDict):
    application_account: NotRequired[str]
    application_provider: NotRequired[str]
