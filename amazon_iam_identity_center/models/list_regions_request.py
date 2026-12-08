from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ListRegionsRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """The Amazon Resource Name (ARN) of the IAM Identity Center instance."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. Default is 100."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The pagination token for the list API. Initially the value is null. Use the output of previous API calls to make
    subsequent calls."""


class ListRegionsRequestDict(TypedDict):
    instance_arn: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
