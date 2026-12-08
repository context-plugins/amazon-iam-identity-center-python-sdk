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
from ..errors.delete_application_authentication_method_error import (
    DeleteApplicationAuthenticationMethodErrorBody,
    delete_application_authentication_method_error_mapper,
)
from ..errors.get_application_authentication_method_error import (
    GetApplicationAuthenticationMethodErrorBody,
    get_application_authentication_method_error_mapper,
)
from ..errors.list_application_authentication_methods_error import (
    ListApplicationAuthenticationMethodsErrorBody,
    list_application_authentication_methods_error_mapper,
)
from ..errors.put_application_authentication_method_error import (
    PutApplicationAuthenticationMethodErrorBody,
    put_application_authentication_method_error_mapper,
)
from ..models.enums.x_amz_target_aws_single_sign_on_application_authentication_method_api import (
    XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
)
from ..models.enums.x_amz_target_delete_application_authentication_method import (
    XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
)
from ..models.enums.x_amz_target_get_application_authentication_method import (
    XAmzTargetGetApplicationAuthenticationMethodOrStr,
)
from ..models.enums.x_amz_target_list_application_authentication_methods import (
    XAmzTargetListApplicationAuthenticationMethodsOrStr,
)
from ..server.server import Server


class ApplicationAuthenticationMethod:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationAuthenticationMethodWithRawResponse(client, server, auth)

    def delete_application_authentication_method(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an authentication method from an application.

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
            self._with_raw_response.delete_application_authentication_method(
                x_amz_target, request_options=request_options
            ),
        )

    def get_application_authentication_method(
        self,
        x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about an authentication method used by an application.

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
            self._with_raw_response.get_application_authentication_method(x_amz_target, request_options=request_options)
        )

    def list_application_authentication_methods(
        self,
        x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all of the authentication methods supported by the specified application.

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
            self._with_raw_response.list_application_authentication_methods(
                x_amz_target, request_options=request_options
            ),
        )

    def put_application_authentication_method(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an authentication method for an application.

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
            self._with_raw_response.put_application_authentication_method(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> ApplicationAuthenticationMethodWithRawResponse:
        return self._with_raw_response


class AsyncApplicationAuthenticationMethod:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationAuthenticationMethodWithRawResponse(client, server, auth)

    async def delete_application_authentication_method(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes an authentication method from an application.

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
            await self._with_raw_response.delete_application_authentication_method(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_application_authentication_method(
        self,
        x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about an authentication method used by an application.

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
            await self._with_raw_response.get_application_authentication_method(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_application_authentication_methods(
        self,
        x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all of the authentication methods supported by the specified application.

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
            await self._with_raw_response.list_application_authentication_methods(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_application_authentication_method(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds or updates an authentication method for an application.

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
            await self._with_raw_response.put_application_authentication_method(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApplicationAuthenticationMethodWithRawResponse:
        return self._with_raw_response


class ApplicationAuthenticationMethodWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_application_authentication_method(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAuthenticationMethodErrorBody]:
        """Deletes an authentication method from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetDeleteApplicationAuthenticationMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_authentication_method_error_mapper,
            request_options=request_options,
        )

    def get_application_authentication_method(
        self,
        x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAuthenticationMethodErrorBody]:
        """Retrieves details about an authentication method used by an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetGetApplicationAuthenticationMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_authentication_method_error_mapper,
            request_options=request_options,
        )

    def list_application_authentication_methods(
        self,
        x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAuthenticationMethodsErrorBody]:
        """Lists all of the authentication methods supported by the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAuthenticationMethods"),
            headers=[
                param[XAmzTargetListApplicationAuthenticationMethodsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_authentication_methods_error_mapper,
            request_options=request_options,
        )

    def put_application_authentication_method(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationAuthenticationMethodErrorBody]:
        """Adds or updates an authentication method for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_application_authentication_method_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationAuthenticationMethodWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_application_authentication_method(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAuthenticationMethodErrorBody]:
        """Deletes an authentication method from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetDeleteApplicationAuthenticationMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_authentication_method_error_mapper,
            request_options=request_options,
        )

    async def get_application_authentication_method(
        self,
        x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAuthenticationMethodErrorBody]:
        """Retrieves details about an authentication method used by an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetGetApplicationAuthenticationMethodOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_authentication_method_error_mapper,
            request_options=request_options,
        )

    async def list_application_authentication_methods(
        self,
        x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAuthenticationMethodsErrorBody]:
        """Lists all of the authentication methods supported by the specified application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAuthenticationMethods"),
            headers=[
                param[XAmzTargetListApplicationAuthenticationMethodsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_authentication_methods_error_mapper,
            request_options=request_options,
        )

    async def put_application_authentication_method(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationAuthenticationMethodErrorBody]:
        """Adds or updates an authentication method for an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAuthenticationMethod"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_application_authentication_method_error_mapper,
            request_options=request_options,
        )
