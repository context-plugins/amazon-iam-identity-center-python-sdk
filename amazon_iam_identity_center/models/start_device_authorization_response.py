from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class StartDeviceAuthorizationResponse(SdkBaseModel):
    device_code: Optional[str] = Field(default=UNSET, alias="deviceCode")
    """The short-lived code that is used by the device when polling for a session token."""

    user_code: Optional[str] = Field(default=UNSET, alias="userCode")
    """A one-time user verification code. This is needed to authorize an in-use device."""

    verification_uri: Optional[str] = Field(default=UNSET, alias="verificationUri")
    """The URI of the verification page that takes the userCode to authorize the device."""

    verification_uri_complete: Optional[str] = Field(default=UNSET, alias="verificationUriComplete")
    """An alternate URL that the client can use to automatically launch a browser. This process skips the manual step in
    which the user visits the verification page and enters their code."""

    expires_in: Optional[int] = Field(default=UNSET, alias="expiresIn")
    """Indicates the number of seconds in which the verification code will become invalid."""

    interval: Optional[int] = UNSET
    """Indicates the number of seconds the client must wait between attempts when polling for a session."""


class StartDeviceAuthorizationResponseDict(TypedDict):
    device_code: NotRequired[str]
    user_code: NotRequired[str]
    verification_uri: NotRequired[str]
    verification_uri_complete: NotRequired[str]
    expires_in: NotRequired[int]
    interval: NotRequired[int]
