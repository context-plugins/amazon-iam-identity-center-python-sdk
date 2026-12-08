from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusDescribeInstanceAccessControlAttributeConfigurationResponse(str, Enum):
    """The status of the attribute configuration process."""

    ENABLED = "ENABLED"
    CREATION_IN_PROGRESS = "CREATION_IN_PROGRESS"
    CREATION_FAILED = "CREATION_FAILED"

    __str__ = str.__str__


StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr: TypeAlias = Annotated[
    StatusDescribeInstanceAccessControlAttributeConfigurationResponse | str,
    open_enum_validator(StatusDescribeInstanceAccessControlAttributeConfigurationResponse),
]
