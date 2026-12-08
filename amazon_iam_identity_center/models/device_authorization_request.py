from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class DeviceAuthorizationRequest(SdkBaseModel):
    client_id: str = Field(alias="clientId")
    """The unique identifier string for the client that is registered with IAM Identity Center. This value should come
    from the persisted result of the RegisterClient API operation."""

    client_secret: str = Field(alias="clientSecret")
    """A secret string that is generated for the client. This value should come from the persisted result of the
    RegisterClient API operation."""

    start_url: str = Field(alias="startUrl")
    """The URL for the Amazon Web Services access portal. For more information, see Using the Amazon Web Services access
    portal in the IAM Identity Center User Guide."""


class DeviceAuthorizationRequestDict(TypedDict):
    client_id: str
    client_secret: str
    start_url: str
