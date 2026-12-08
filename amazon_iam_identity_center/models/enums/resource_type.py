from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceType(str, Enum):
    """An enum object indicating the type of resource in the identity store service. Valid values include USER, GROUP,
    and IDENTITY_STORE."""

    GROUP = "GROUP"
    USER = "USER"
    IDENTITY_STORE = "IDENTITY_STORE"
    GROUP_MEMBERSHIP = "GROUP_MEMBERSHIP"
    RESOURCE_POLICY = "RESOURCE_POLICY"

    __str__ = str.__str__


ResourceTypeOrStr: TypeAlias = Annotated[ResourceType | str, open_enum_validator(ResourceType)]
