from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonUniquenessconstraintviolation(str, Enum):
    """Indicates the reason for a conflict error when the service is unable to access a Customer Managed KMS key. For
    non-KMS permission errors, this field is not included."""

    UNIQUENESS_CONSTRAINT_VIOLATION = "UNIQUENESS_CONSTRAINT_VIOLATION"
    CONCURRENT_MODIFICATION = "CONCURRENT_MODIFICATION"

    __str__ = str.__str__


ReasonUniquenessconstraintviolationOrStr: TypeAlias = Annotated[
    ReasonUniquenessconstraintviolation | str, open_enum_validator(ReasonUniquenessconstraintviolation)
]
