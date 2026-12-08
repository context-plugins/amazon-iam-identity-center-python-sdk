from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EncryptionStatus(str, Enum):
    """The current status of encryption configuration."""

    UPDATING = "UPDATING"
    ENABLED = "ENABLED"
    UPDATE_FAILED = "UPDATE_FAILED"

    __str__ = str.__str__


EncryptionStatusOrStr: TypeAlias = Annotated[EncryptionStatus | str, open_enum_validator(EncryptionStatus)]
