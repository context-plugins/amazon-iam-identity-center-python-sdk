from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.encryption_status import EncryptionStatusOrStr
from .enums.key_type import KeyTypeOrStr


class EncryptionConfigurationDetails(SdkBaseModel):
    key_type: Optional[KeyTypeOrStr] = Field(default=UNSET, alias="KeyType")
    """The type of KMS key used for encryption."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the KMS key currently used to encrypt data in your IAM Identity Center instance."""

    encryption_status: Optional[EncryptionStatusOrStr] = Field(default=UNSET, alias="EncryptionStatus")
    """The current status of encryption configuration."""

    encryption_status_reason: Optional[str] = Field(default=UNSET, alias="EncryptionStatusReason")
    """Provides additional context about the current encryption status. This field is particularly useful when the
    encryption status is UPDATE_FAILED. When encryption configuration update fails, this field contains information
    about the cause, which may include KMS key access issues, key not found errors, invalid key configuration, key in an
    invalid state, or a disabled key."""


class EncryptionConfigurationDetailsDict(TypedDict):
    key_type: NotRequired[KeyTypeOrStr]
    kms_key_arn: NotRequired[str]
    encryption_status: NotRequired[EncryptionStatusOrStr]
    encryption_status_reason: NotRequired[str]
