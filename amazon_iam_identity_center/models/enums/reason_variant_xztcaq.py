from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonVariantXztcaq(str, Enum):
    """A string that uniquely identifies a reason for the error."""

    KMS_ACCESS_DENIED_EXCEPTION = "KMS_AccessDeniedException"

    __str__ = str.__str__


ReasonVariantXztcaqOrStr: TypeAlias = Annotated[ReasonVariantXztcaq | str, open_enum_validator(ReasonVariantXztcaq)]
