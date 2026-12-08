from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict


class UpdateInstanceRequest(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Updates the instance name."""

    instance_arn: str = Field(alias="InstanceArn")
    """The ARN of the instance of IAM Identity Center under which the operation will run. For more information about
    ARNs, see Amazon Resource Names (ARNs) and Amazon Web Services Service Namespaces in the Amazon Web Services General
    Reference."""

    encryption_configuration: Optional[EncryptionConfiguration] = Field(default=UNSET, alias="EncryptionConfiguration")
    permission_sets_enabled: Optional[bool] = Field(default=UNSET, alias="PermissionSetsEnabled")
    """Enables permission sets for this Identity Center instance. The only accepted value is true . After permission
    sets are enabled, they cannot be disabled. You can't set EncryptionConfiguration and PermissionSetsEnabled in the
    same request. To configure both, make two separate UpdateInstance calls. You can make these calls in parallel."""


class UpdateInstanceRequestDict(TypedDict):
    name: NotRequired[str]
    instance_arn: str
    encryption_configuration: NotRequired[EncryptionConfigurationDict]
    permission_sets_enabled: NotRequired[bool]
