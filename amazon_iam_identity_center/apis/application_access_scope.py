from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    param,
    unwrap,
)
from ..errors.delete_application_access_scope_error import (
    DeleteApplicationAccessScopeErrorBody,
    delete_application_access_scope_error_mapper,
)
from ..errors.get_application_access_scope_error import (
    GetApplicationAccessScopeErrorBody,
    get_application_access_scope_error_mapper,
)
from ..errors.list_application_access_scopes_error import (
    ListApplicationAccessScopesErrorBody,
    list_application_access_scopes_error_mapper,
)
from ..errors.put_application_access_scope_error import (
    PutApplicationAccessScopeErrorBody,
    put_application_access_scope_error_mapper,
)
from ..models.enums.x_amz_target import XAmzTargetOrStr
from ..models.enums.x_amz_target_delete_application_access_scope import XAmzTargetDeleteApplicationAccessScopeOrStr
from ..models.enums.x_amz_target_get_application_access_scope import XAmzTargetGetApplicationAccessScopeOrStr
from ..models.enums.x_amz_target_list_application_access_scopes import XAmzTargetListApplicationAccessScopesOrStr
from ..server.server import Server


class ApplicationAccessScope:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationAccessScopeWithRawResponse(client, server, auth)

    def delete_application_access_scope(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IAM Identity Center access scope from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.delete_application_access_scope(x_amz_target, request_options=request_options)
        )

    def get_application_access_scope(
        self,
        x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_application_access_scope(x_amz_target, request_options=request_options)
        )

    def list_application_access_scopes(
        self,
        x_amz_target: XAmzTargetListApplicationAccessScopesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the access scopes and authorized targets associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_application_access_scopes(x_amz_target, request_options=request_options)
        )

    def put_application_access_scope(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_application_access_scope(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationAccessScopeWithRawResponse:
        return self._with_raw_response


class AsyncApplicationAccessScope:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationAccessScopeWithRawResponse(client, server, auth)

    async def delete_application_access_scope(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an IAM Identity Center access scope from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.delete_application_access_scope(x_amz_target, request_options=request_options)
        )

    async def get_application_access_scope(
        self,
        x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_application_access_scope(x_amz_target, request_options=request_options)
        )

    async def list_application_access_scopes(
        self,
        x_amz_target: XAmzTargetListApplicationAccessScopesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the access scopes and authorized targets associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_application_access_scopes(x_amz_target, request_options=request_options)
        )

    async def put_application_access_scope(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_application_access_scope(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationAccessScopeWithRawResponse:
        return self._with_raw_response


class ApplicationAccessScopeWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_application_access_scope(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAccessScopeErrorBody]:
        """Deletes an IAM Identity Center access scope from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAccessScope"),
            headers=[
                param[XAmzTargetDeleteApplicationAccessScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_access_scope_error_mapper,
            request_options=request_options,
        )

    def get_application_access_scope(
        self,
        x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAccessScopeErrorBody]:
        """Retrieves the authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAccessScope"),
            headers=[
                param[XAmzTargetGetApplicationAccessScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_access_scope_error_mapper,
            request_options=request_options,
        )

    def list_application_access_scopes(
        self,
        x_amz_target: XAmzTargetListApplicationAccessScopesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAccessScopesErrorBody]:
        """Lists the access scopes and authorized targets associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAccessScopes"),
            headers=[
                param[XAmzTargetListApplicationAccessScopesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_access_scopes_error_mapper,
            request_options=request_options,
        )

    def put_application_access_scope(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutApplicationAccessScopeErrorBody]:
        """Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAccessScope"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_application_access_scope_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationAccessScopeWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_application_access_scope(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAccessScopeErrorBody]:
        """Deletes an IAM Identity Center access scope from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAccessScope"),
            headers=[
                param[XAmzTargetDeleteApplicationAccessScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_access_scope_error_mapper,
            request_options=request_options,
        )

    async def get_application_access_scope(
        self,
        x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAccessScopeErrorBody]:
        """Retrieves the authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAccessScope"),
            headers=[
                param[XAmzTargetGetApplicationAccessScopeOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_access_scope_error_mapper,
            request_options=request_options,
        )

    async def list_application_access_scopes(
        self,
        x_amz_target: XAmzTargetListApplicationAccessScopesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAccessScopesErrorBody]:
        """Lists the access scopes and authorized targets associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAccessScopes"),
            headers=[
                param[XAmzTargetListApplicationAccessScopesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_access_scopes_error_mapper,
            request_options=request_options,
        )

    async def put_application_access_scope(
        self, x_amz_target: XAmzTargetOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, PutApplicationAccessScopeErrorBody]:
        """Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAccessScope"),
            headers=[param[XAmzTargetOrStr]("X-Amz-Target", x_amz_target), param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_application_access_scope_error_mapper,
            request_options=request_options,
        )
