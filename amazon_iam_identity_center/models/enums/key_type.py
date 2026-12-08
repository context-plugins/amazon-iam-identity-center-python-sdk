from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class KeyType(str, Enum):
    """The type of KMS key used for encryption."""

    AWS_OWNED_KMS_KEY = "AWS_OWNED_KMS_KEY"
    CUSTOMER_MANAGED_KEY = "CUSTOMER_MANAGED_KEY"

    __str__ = str.__str__


KeyTypeOrStr: TypeAlias = Annotated[KeyType | str, open_enum_validator(KeyType)]
