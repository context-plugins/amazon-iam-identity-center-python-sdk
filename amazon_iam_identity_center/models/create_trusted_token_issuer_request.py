from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .trusted_token_issuer_configuration import TrustedTokenIssuerConfiguration, TrustedTokenIssuerConfigurationDict


class CreateTrustedTokenIssuerRequest(SdkBaseModel):
    instance_arn: str = Field(alias="InstanceArn")
    """Specifies the ARN of the instance of IAM Identity Center to contain the new trusted token issuer
    configuration."""

    name: str = Field(alias="Name")
    """Specifies the name of the new trusted token issuer configuration."""

    trusted_token_issuer_type: Literal["OIDC_JWT"] = Field(default="OIDC_JWT", alias="TrustedTokenIssuerType")
    """Specifies the type of the new trusted token issuer."""

    trusted_token_issuer_configuration: TrustedTokenIssuerConfiguration = Field(alias="TrustedTokenIssuerConfiguration")
    """Exactly one member is set."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Specifies a unique, case-sensitive ID that you provide to ensure the idempotency of the request. This lets you
    safely retry the request without accidentally performing the same operation a second time. Passing the same value to
    a later call to an operation requires that you also pass the same value for all other parameters. We recommend that
    you use a UUID type of value.. If you don't provide this value, then Amazon Web Services generates a random one for
    you. If you retry the operation with the same ClientToken, but with different parameters, the retry fails with an
    IdempotentParameterMismatc"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Specifies tags to be attached to the new trusted token issuer configuration."""


class CreateTrustedTokenIssuerRequestDict(TypedDict):
    instance_arn: str
    name: str
    trusted_token_issuer_type: Literal["OIDC_JWT"]
    trusted_token_issuer_configuration: TrustedTokenIssuerConfigurationDict
    client_token: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
