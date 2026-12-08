from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_type import KeyTypeOrStr


class EncryptionConfiguration(SdkBaseModel):
    key_type: KeyTypeOrStr = Field(alias="KeyType")
    """The type of KMS key used for encryption."""

    kms_key_arn: Optional[str] = Field(default=UNSET, alias="KmsKeyArn")
    """The ARN of the KMS key used to encrypt data. Required when KeyType is CUSTOMER_MANAGED_KEY. Cannot be specified
    when KeyType is AWS_OWNED_KMS_KEY."""


class EncryptionConfigurationDict(TypedDict):
    key_type: KeyTypeOrStr
    kms_key_arn: NotRequired[str]
