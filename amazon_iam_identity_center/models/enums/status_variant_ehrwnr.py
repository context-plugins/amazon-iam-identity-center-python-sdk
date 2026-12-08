from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantEhrwnr(str, Enum):
    """Specifies whether the application is enabled or disabled."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantEhrwnrOrStr: TypeAlias = Annotated[StatusVariantEhrwnr | str, open_enum_validator(StatusVariantEhrwnr)]
