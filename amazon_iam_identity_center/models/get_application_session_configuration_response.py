from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.user_background_session_application_status import UserBackgroundSessionApplicationStatusOrStr


class GetApplicationSessionConfigurationResponse(SdkBaseModel):
    user_background_session_application_status: Optional[UserBackgroundSessionApplicationStatusOrStr] = Field(
        default=UNSET, alias="UserBackgroundSessionApplicationStatus"
    )
    """The status of user background sessions for the application."""


class GetApplicationSessionConfigurationResponseDict(TypedDict):
    user_background_session_application_status: NotRequired[UserBackgroundSessionApplicationStatusOrStr]
