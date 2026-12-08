from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAwsSingleSignOnAwsSingleSignOnAdminApi(str, Enum):
    """The status of the permission set provisioning process."""

    IN_PROGRESS = "IN_PROGRESS"
    FAILED = "FAILED"
    SUCCEEDED = "SUCCEEDED"

    __str__ = str.__str__


StatusAwsSingleSignOnAwsSingleSignOnAdminApiOrStr: TypeAlias = Annotated[
    StatusAwsSingleSignOnAwsSingleSignOnAdminApi | str,
    open_enum_validator(StatusAwsSingleSignOnAwsSingleSignOnAdminApi),
]
