from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsinvalidarn(str, Enum):
    """Indicates the reason for the validation error when the service is unable to access a Customer Managed KMS key.
    For non-KMS permission errors, this field is not included."""

    KMS_INVALID_ARN = "KMS_INVALID_ARN"
    KMS_INVALID_KEY_USAGE = "KMS_INVALID_KEY_USAGE"
    KMS_INVALID_STATE = "KMS_INVALID_STATE"
    KMS_DISABLED = "KMS_DISABLED"

    __str__ = str.__str__


ReasonKmsinvalidarnOrStr: TypeAlias = Annotated[ReasonKmsinvalidarn | str, open_enum_validator(ReasonKmsinvalidarn)]
