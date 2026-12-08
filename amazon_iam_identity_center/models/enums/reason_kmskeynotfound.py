from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmskeynotfound(str, Enum):
    """Indicates the reason for a resource not found error when the service is unable to access a Customer Managed KMS
    key. For non-KMS permission errors, this field is not included."""

    KMS_KEY_NOT_FOUND = "KMS_KEY_NOT_FOUND"

    __str__ = str.__str__


ReasonKmskeynotfoundOrStr: TypeAlias = Annotated[ReasonKmskeynotfound | str, open_enum_validator(ReasonKmskeynotfound)]
