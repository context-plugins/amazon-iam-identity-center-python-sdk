from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListApplicationAssignmentsFilter(SdkBaseModel):
    application_arn: Optional[str] = Field(default=UNSET, alias="ApplicationArn")
    """The ARN of an application."""


class ListApplicationAssignmentsFilterDict(TypedDict):
    application_arn: NotRequired[str]
