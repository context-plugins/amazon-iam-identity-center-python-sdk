from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateIdentityStore(str, Enum):
    AWS_IDENTITY_STORE_UPDATE_IDENTITY_STORE = "AWSIdentityStore.UpdateIdentityStore"

    __str__ = str.__str__


XAmzTargetUpdateIdentityStoreOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateIdentityStore | str, open_enum_validator(XAmzTargetUpdateIdentityStore)
]
