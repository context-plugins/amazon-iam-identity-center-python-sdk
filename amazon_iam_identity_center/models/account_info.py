from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AccountInfo(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    """The identifier of the AWS account that is assigned to the user."""

    account_name: Optional[str] = Field(default=UNSET, alias="accountName")
    """The display name of the AWS account that is assigned to the user."""

    email_address: Optional[str] = Field(default=UNSET, alias="emailAddress")
    """The email address of the AWS account that is assigned to the user."""


class AccountInfoDict(TypedDict):
    account_id: NotRequired[str]
    account_name: NotRequired[str]
    email_address: NotRequired[str]
