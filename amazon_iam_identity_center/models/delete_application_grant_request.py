from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.grant_type import GrantTypeOrStr


class DeleteApplicationGrantRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application with the grant to delete."""

    grant_type: GrantTypeOrStr = Field(alias="GrantType")
    """Specifies the type of grant to delete from the application."""


class DeleteApplicationGrantRequestDict(TypedDict):
    application_arn: str
    grant_type: GrantTypeOrStr
