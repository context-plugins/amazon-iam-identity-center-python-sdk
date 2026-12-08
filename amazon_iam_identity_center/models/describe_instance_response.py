from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .encryption_configuration_details import EncryptionConfigurationDetails, EncryptionConfigurationDetailsDict
from .enums.status_aws_single_sign_on_instance_api import StatusAwsSingleSignOnInstanceApiOrStr
from .region_metadata import RegionMetadata, RegionMetadataDict


class DescribeInstanceResponse(SdkBaseModel):
    instance_arn: Optional[str] = Field(default=UNSET, alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    identity_store_id: Optional[str] = Field(default=UNSET, alias="IdentityStoreId")
    """The identifier of the identity store that is connected to the instance of IAM Identity Center."""

    identity_store_arn: Optional[str] = Field(default=UNSET, alias="IdentityStoreArn")
    """The ARN of the identity store that is connected to the instance of IAM Identity Center."""

    owner_account_id: Optional[str] = Field(default=UNSET, alias="OwnerAccountId")
    """The identifier of the Amazon Web Services account for which the instance was created."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Specifies the instance name."""

    created_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreatedDate")
    """The date the instance was created."""

    status: Optional[StatusAwsSingleSignOnInstanceApiOrStr] = Field(default=UNSET, alias="Status")
    """The status of the instance."""

    status_reason: Optional[str] = Field(default=UNSET, alias="StatusReason")
    """Provides additional context about the current status of the IAM Identity Center instance. This field is
    particularly useful when an instance is in a non-ACTIVE state, such as CREATE_FAILED. When an instance fails to
    create or update, this field contains information about the cause, which may include issues with KMS key
    configuration, permission problems with the specified KMS key, or service-related errors."""

    primary_region: Optional[str] = Field(default=UNSET, alias="PrimaryRegion")
    """The primary Region where the IAM Identity Center instance was originally enabled. The primary Region cannot be
    removed."""

    regions: Optional[list[RegionMetadata]] = Field(default=UNSET, alias="Regions")
    """The list of Regions enabled in the IAM Identity Center instance, including Regions with ACTIVE, ADDING, or
    REMOVING status."""

    encryption_configuration_details: Optional[EncryptionConfigurationDetails] = Field(
        default=UNSET, alias="EncryptionConfigurationDetails"
    )
    permission_sets_enabled: Optional[bool] = Field(default=UNSET, alias="PermissionSetsEnabled")
    """Indicates whether permission sets are enabled for this Identity Center instance."""


class DescribeInstanceResponseDict(TypedDict):
    instance_arn: NotRequired[str]
    identity_store_id: NotRequired[str]
    identity_store_arn: NotRequired[str]
    owner_account_id: NotRequired[str]
    name: NotRequired[str]
    created_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusAwsSingleSignOnInstanceApiOrStr]
    status_reason: NotRequired[str]
    primary_region: NotRequired[str]
    regions: NotRequired[list[RegionMetadataDict]]
    encryption_configuration_details: NotRequired[EncryptionConfigurationDetailsDict]
    permission_sets_enabled: NotRequired[bool]
