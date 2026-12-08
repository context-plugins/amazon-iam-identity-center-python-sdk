from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi(str, Enum):
    AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS = "AWSIdentityStore.IsMemberInGroups"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi | str,
    open_enum_validator(XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi),
]
