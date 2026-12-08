from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetApplicationAssignmentConfigurationRequest(SdkBaseModel):
    application_arn: str = Field(alias="ApplicationArn")
    """Specifies the ARN of the application. For more information about ARNs, see Amazon Resource Names (ARNs) and
    Amazon Web Services Service Namespaces in the Amazon Web Services General Reference."""


class GetApplicationAssignmentConfigurationRequestDict(TypedDict):
    application_arn: str
