from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.application_access_scope import AsyncApplicationAccessScope
from .apis.application_api import AsyncApplicationApi
from .apis.application_assignment_api import AsyncApplicationAssignmentApi
from .apis.application_authentication_method import AsyncApplicationAuthenticationMethod
from .apis.application_grant import AsyncApplicationGrant
from .apis.aws_single_sign_on_admin import AsyncAwsSingleSignOnAdmin
from .apis.aws_sso_identity_store import AsyncAwsSsoIdentityStore
from .apis.identity_store_api import AsyncIdentityStoreApi
from .apis.instance import AsyncInstance
from .apis.operations import AsyncOperations
from .apis.region import AsyncRegion
from .apis.trusted_token_issuer import AsyncTrustedTokenIssuer
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonIamIdentityCenterClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonIamIdentityCenterClient(BaseAmazonIamIdentityCenterClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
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
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
        )

    @cached_property
    def application_api(self) -> AsyncApplicationApi:
        return AsyncApplicationApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application_access_scope(self) -> AsyncApplicationAccessScope:
        return AsyncApplicationAccessScope(self._raw_client, self._server, self._auth)

    @cached_property
    def application_assignment_api(self) -> AsyncApplicationAssignmentApi:
        return AsyncApplicationAssignmentApi(self._raw_client, self._server, self._auth)

    @cached_property
    def application_authentication_method(self) -> AsyncApplicationAuthenticationMethod:
        return AsyncApplicationAuthenticationMethod(self._raw_client, self._server, self._auth)

    @cached_property
    def application_grant(self) -> AsyncApplicationGrant:
        return AsyncApplicationGrant(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_single_sign_on_admin(self) -> AsyncAwsSingleSignOnAdmin:
        return AsyncAwsSingleSignOnAdmin(self._raw_client, self._server, self._auth)

    @cached_property
    def aws_sso_identity_store(self) -> AsyncAwsSsoIdentityStore:
        return AsyncAwsSsoIdentityStore(self._raw_client, self._server, self._auth)

    @cached_property
    def identity_store_api(self) -> AsyncIdentityStoreApi:
        return AsyncIdentityStoreApi(self._raw_client, self._server, self._auth)

    @cached_property
    def instance(self) -> AsyncInstance:
        return AsyncInstance(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def region(self) -> AsyncRegion:
        return AsyncRegion(self._raw_client, self._server, self._auth)

    @cached_property
    def trusted_token_issuer(self) -> AsyncTrustedTokenIssuer:
        return AsyncTrustedTokenIssuer(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonIamIdentityCenterClient
