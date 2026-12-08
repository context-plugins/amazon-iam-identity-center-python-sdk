from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListIdentityStores(str, Enum):
    AWS_IDENTITY_STORE_LIST_IDENTITY_STORES = "AWSIdentityStore.ListIdentityStores"

    __str__ = str.__str__


XAmzTargetListIdentityStoresOrStr: TypeAlias = Annotated[
    XAmzTargetListIdentityStores | str, open_enum_validator(XAmzTargetListIdentityStores)
]
