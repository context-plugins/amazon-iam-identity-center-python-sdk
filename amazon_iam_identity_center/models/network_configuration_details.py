from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkConfigurationDetails(SdkBaseModel):
    vpce_access_required: bool = Field(alias="VpceAccessRequired")
    """Specifies whether the identity store can be accessed only through a virtual private cloud (VPC) endpoint. When
    set to true, requests must originate from a VPC endpoint."""

    api_restrict_source_vpcs: Optional[list[str]] = Field(default=UNSET, alias="ApiRestrictSourceVpcs")
    """A list of virtual private cloud (VPC) ARNs that are allowed to access the identity store API operations. A
    request is denied unless it originates from a VPC in this list, or from an IP address in ApiAllowSourceIps if one is
    configured. If this field is empty, access isn't restricted to specific VPCs, but the VPC endpoint requirement from
    VpceAccessRequired still applies."""

    api_allow_source_ips: Optional[list[str]] = Field(default=UNSET, alias="ApiAllowSourceIps")
    """A list of IP address CIDR ranges that are allowed to access the identity store API operations. A request from an
    IP address in this list bypasses the identity store's other API network controls: it's permitted even if it doesn't
    come through a VPC endpoint required by VpceAccessRequired, and even if it doesn't originate from a VPC in
    ApiRestrictSourceVpcs. If this field is empty, no such IP address exception applies."""

    scim_allow_source_ips: Optional[list[str]] = Field(default=UNSET, alias="ScimAllowSourceIps")
    """A list of IP address CIDR ranges that are allowed to access the identity store through the System for
    Cross-domain Identity Management (SCIM) protocol. Requests from IP addresses outside these ranges are denied. If
    this field is empty, SCIM requests remain subject to the identity store's other network controls, such as the VPC
    endpoint requirement."""


class NetworkConfigurationDetailsDict(TypedDict):
    vpce_access_required: bool
    api_restrict_source_vpcs: NotRequired[list[str]]
    api_allow_source_ips: NotRequired[list[str]]
    scim_allow_source_ips: NotRequired[list[str]]
