from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.application_access_scope import ApplicationAccessScope
from .apis.application_api import ApplicationApi
from .apis.application_assignment_api import ApplicationAssignmentApi
from .apis.application_authentication_method import ApplicationAuthenticationMethod
from .apis.application_grant import ApplicationGrant
from .apis.aws_single_sign_on_admin import AwsSingleSignOnAdmin
from .apis.aws_sso_identity_store import AwsSsoIdentityStore
from .apis.identity_store_api import IdentityStoreApi
from .apis.instance import Instance
from .apis.operations import Operations
from .apis.region import Region
from .apis.trusted_token_issuer import TrustedTokenIssuer
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIamIdentityCenterClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonIamIdentityCenterClient(BaseAmazonIamIdentityCenterClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonIamIdentityCenterClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_IAM_IDENTITY_CENTER_SIGV4", "").strip() or None
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4")
        )

    @cached_property
    def application_api(self) -> ApplicationApi:
        return ApplicationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application_access_scope(self) -> ApplicationAccessScope:
        return ApplicationAccessScope(self._raw_client, self._server, self._auth)

    @cached_property
    def application_assignment_api(self) -> ApplicationAssignmentApi:
        return ApplicationAssignmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application_authentication_method(self) -> ApplicationAuthenticationMethod:
        return ApplicationAuthenticationMethod(self._raw_client, self._server, self._auth)

    @cached_property
    def application_grant(self) -> ApplicationGrant:
        return ApplicationGrant(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_single_sign_on_admin(self) -> AwsSingleSignOnAdmin:
        return AwsSingleSignOnAdmin(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_sso_identity_store(self) -> AwsSsoIdentityStore:
        return AwsSsoIdentityStore(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_store_api(self) -> IdentityStoreApi:
        return IdentityStoreApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance(self) -> Instance:
        return Instance(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def region(self) -> Region:
        return Region(self._raw_client, self._server, self._auth)

    @cached_property
    def trusted_token_issuer(self) -> TrustedTokenIssuer:
        return TrustedTokenIssuer(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonIamIdentityCenterClient
