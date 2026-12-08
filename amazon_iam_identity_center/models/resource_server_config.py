from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_server_scope_details import ResourceServerScopeDetails, ResourceServerScopeDetailsDict


class ResourceServerConfig(SdkBaseModel):
    scopes: Optional[dict[str, ResourceServerScopeDetails]] = Field(default=UNSET, alias="Scopes")
    """A list of the IAM Identity Center access scopes that are associated with this resource server."""


class ResourceServerConfigDict(TypedDict):
    scopes: NotRequired[dict[str, ResourceServerScopeDetailsDict]]
