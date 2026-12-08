from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsaccessdenied(str, Enum):
    """Indicates the reason for an access denial when returned by KMS while accessing a Customer Managed KMS key. For
    non-KMS access-denied errors, this field is not included."""

    KMS_ACCESS_DENIED = "KMS_ACCESS_DENIED"

    __str__ = str.__str__


ReasonKmsaccessdeniedOrStr: TypeAlias = Annotated[
    ReasonKmsaccessdenied | str, open_enum_validator(ReasonKmsaccessdenied)
]
