from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_instance_metadata import StatusInstanceMetadataOrStr
from .region_metadata import RegionMetadata, RegionMetadataDict


class InstanceMetadata(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the Identity Center instance under which the operation will be executed. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    identity_store_id: Optional[str] = Field(default=UNSET, alias="IdentityStoreId")
    """The identifier of the identity store that is connected to the Identity Center instance."""

    identity_store_arn: Optional[str] = Field(default=UNSET, alias="IdentityStoreArn")
    """The ARN of the identity store that is connected to the Identity Center instance."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The Amazon Web Services account ID number of the owner of the Identity Center instance."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the Identity Center instance."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date and time that the Identity Center instance was created."""

    status: Optional[StatusInstanceMetadataOrStr] = Field(default=UNSET, alias="Status")
    """The current status of this Identity Center instance."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Provides additional context about the current status of the IAM Identity Center instance. This field is
    particularly useful when an instance is in a non-ACTIVE state, such as CREATE_FAILED. When an instance creation
    fails, this field contains information about the cause, which may include issues with KMS key configuration or
    insufficient permissions."""

    primary_region: Optional[str] = Field(default=UNSET, alias="PrimaryRegion")
    """The primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be
    removed."""

    regions: Optional[list[RegionMetadata]] = Field(default=UNSET, alias="Regions")
    """The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or
    REMOVING status."""


class InstanceMetadataDict(TypedDict):
    instance_arn: NotRequired[str]
    identity_store_id: NotRequired[str]
    identity_store_arn: NotRequired[str]
    owner_account_id: NotRequired[str]
    name: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusInstanceMetadataOrStr]
    status_reason: NotRequired[str]
    primary_region: NotRequired[str]
    regions: NotRequired[list[RegionMetadataDict]]
