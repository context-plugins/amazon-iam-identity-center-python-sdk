from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAwsSingleSignOnIdentityStoreApi(str, Enum):
    AWS_IDENTITY_STORE_DESCRIBE_IDENTITY_STORE = "AWSIdentityStore.DescribeIdentityStore"

    __str__ = str.__str__


XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr: TypeAlias = Annotated[
    XAmzTargetAwsSingleSignOnIdentityStoreApi | str, open_enum_validator(XAmzTargetAwsSingleSignOnIdentityStoreApi)
]
