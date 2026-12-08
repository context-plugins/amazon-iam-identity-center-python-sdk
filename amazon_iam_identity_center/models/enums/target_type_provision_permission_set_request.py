from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TargetTypeProvisionPermissionSetRequest(str, Enum):
    """The entity type for which the assignment will be created."""

    AWS_ACCOUNT = "AWS_ACCOUNT"
    ALL_PROVISIONED_ACCOUNTS = "ALL_PROVISIONED_ACCOUNTS"

    __str__ = str.__str__


TargetTypeProvisionPermissionSetRequestOrStr: TypeAlias = Annotated[
    TargetTypeProvisionPermissionSetRequest | str, open_enum_validator(TargetTypeProvisionPermissionSetRequest)
]
