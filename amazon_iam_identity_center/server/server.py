from __future__ import annotations

from dataclasses import dataclass

from ..core import UrlTemplate
from .server_config import ServerConfig


@dataclass(frozen=True, slots=True)
class Server:
    config: ServerConfig

    def default(self, path: str) -> UrlTemplate:
        return self.config.default.resolve(path)

    def default_aws_single_sign_on_aws_sso_identity_store_api(self, path: str) -> UrlTemplate:
        return self.config.default_aws_single_sign_on_aws_sso_identity_store_api.resolve(path)

    def tertiary(self, path: str) -> UrlTemplate:
        return self.config.tertiary.resolve(path)

    def quaternary(self, path: str) -> UrlTemplate:
        return self.config.quaternary.resolve(path)
