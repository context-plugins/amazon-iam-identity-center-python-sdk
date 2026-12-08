from __future__ import annotations

from typing import TypeAlias

from pydantic import BaseModel, ConfigDict, Field
from typing_extensions import NotRequired, TypedDict

from ..core import UrlTemplate, param


class DefaultConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://sso.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class DefaultAwsSingleSignOnAwsSsoIdentityStoreApiConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://identitystore.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class DefaultAwsSingleSignOnAwsSsoIdentityStoreApiConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class TertiaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://portal.sso.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class TertiaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class QuaternaryConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    base_url: str = "https://oidc.{region}.amazonaws.com"
    region: str = "us-east-1"

    def resolve(self, path: str) -> UrlTemplate:
        return UrlTemplate(base_url=self.base_url, path=path, variables=[param[str]("region", self.region)])


class QuaternaryConfigDict(TypedDict):
    base_url: NotRequired[str]
    region: NotRequired[str]


class ServerConfig(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")
    default: DefaultConfig = Field(default_factory=DefaultConfig)
    default_aws_single_sign_on_aws_sso_identity_store_api: DefaultAwsSingleSignOnAwsSsoIdentityStoreApiConfig = Field(
        default_factory=DefaultAwsSingleSignOnAwsSsoIdentityStoreApiConfig
    )
    tertiary: TertiaryConfig = Field(default_factory=TertiaryConfig)
    quaternary: QuaternaryConfig = Field(default_factory=QuaternaryConfig)

    @classmethod
    def coerce(cls, value: ServerConfigOrDict | None) -> ServerConfig:
        if isinstance(value, cls):
            return value
        return cls.model_validate(value if value is not None else {})


class ServerConfigDict(TypedDict):
    default: NotRequired[DefaultConfigDict]
    default_aws_single_sign_on_aws_sso_identity_store_api: NotRequired[
        DefaultAwsSingleSignOnAwsSsoIdentityStoreApiConfigDict
    ]
    tertiary: NotRequired[TertiaryConfigDict]
    quaternary: NotRequired[QuaternaryConfigDict]


ServerConfigOrDict: TypeAlias = ServerConfig | ServerConfigDict
