from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RoleCredentials(SdkBaseModel):
    access_key_id: Optional[str] = Field(default=UNSET, alias="accessKeyId")
    """The identifier used for the temporary security credentials. For more information, see Using Temporary Security
    Credentials to Request Access to AWS Resources in the AWS IAM User Guide."""

    secret_access_key: Optional[str] = Field(default=UNSET, alias="secretAccessKey")
    """The key that is used to sign the request. For more information, see Using Temporary Security Credentials to
    Request Access to AWS Resources in the AWS IAM User Guide."""

    session_token: Optional[str] = Field(default=UNSET, alias="sessionToken")
    """The token used for temporary credentials. For more information, see Using Temporary Security Credentials to
    Request Access to AWS Resources in the AWS IAM User Guide."""

    expiration: Optional[int] = UNSET
    """The date on which temporary security credentials expire."""


class RoleCredentialsDict(TypedDict):
    access_key_id: NotRequired[str]
    secret_access_key: NotRequired[str]
    session_token: NotRequired[str]
    expiration: NotRequired[int]
