from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonKmsthrottling(str, Enum):
    """Indicates the reason for the throttling error when the service is unable to access a Customer Managed KMS key.
    For non-KMS permission errors, this field is not included."""

    KMS_THROTTLING = "KMS_THROTTLING"

    __str__ = str.__str__


ReasonKmsthrottlingOrStr: TypeAlias = Annotated[ReasonKmsthrottling | str, open_enum_validator(ReasonKmsthrottling)]
