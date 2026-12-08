from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application_provider import ApplicationProvider, ApplicationProviderDict


class ListApplicationProvidersResponse(SdkBaseModel):
    application_providers: Optional[list[ApplicationProvider]] = Field(default=UNSET, alias="ApplicationProviders")
    """An array list of structures that describe application providers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """If present, this value indicates that more output is available than is included in the current response. Use this
    value in the NextToken request parameter in a subsequent call to the operation to get the next part of the output.
    You should repeat this until the NextToken response element comes back as null. This indicates that this is the last
    page of results."""


class ListApplicationProvidersResponseDict(TypedDict):
    application_providers: NotRequired[list[ApplicationProviderDict]]
    next_token: NotRequired[str]
