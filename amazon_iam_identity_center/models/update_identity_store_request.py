from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict


class UpdateIdentityStoreRequest(SdkBaseModel):
    identity_store_id: str = Field(alias="IdentityStoreId")
    """The globally unique identifier for the identity store. You can specify the identity store by ID or by Amazon
    Resource Name (ARN). For example, identity store ID d-1234567890 or identity store ARN
    arn:aws:identitystore::111122223333:identitystore/d-1234567890."""

    network_configuration: Optional[NetworkConfiguration] = Field(default=UNSET, alias="NetworkConfiguration")


class UpdateIdentityStoreRequestDict(TypedDict):
    identity_store_id: str
    network_configuration: NotRequired[NetworkConfigurationDict]
