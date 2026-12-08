from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_background_session_application_status import UserBackgroundSessionApplicationStatusOrStr


class PutApplicationSessionConfigurationRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """The Amazon Resource Name (ARN) of the application for which to update the session configuration."""

    user_background_session_application_status: Optional[UserBackgroundSessionApplicationStatusOrStr] = Field(
        default=UNSET, alias="UserBackgroundSessionApplicationStatus"
    )
    """The status of user background sessions for the application."""


class PutApplicationSessionConfigurationRequestDict(TypedDict):
    application_arn: str
    user_background_session_application_status: NotRequired[UserBackgroundSessionApplicationStatusOrStr]
