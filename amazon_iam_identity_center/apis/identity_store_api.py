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
from ..errors.describe_identity_store_error import DescribeIdentityStoreErrorBody, describe_identity_store_error_mapper
from ..errors.list_identity_stores_error import ListIdentityStoresErrorBody, list_identity_stores_error_mapper
from ..errors.update_identity_store_error import UpdateIdentityStoreErrorBody, update_identity_store_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_identity_store_api import (
    XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
)
from ..models.enums.x_amz_target_list_identity_stores import XAmzTargetListIdentityStoresOrStr
from ..models.enums.x_amz_target_update_identity_store import XAmzTargetUpdateIdentityStoreOrStr
from ..server.server import Server


class IdentityStoreApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = IdentityStoreApiWithRawResponse(client, server, auth)

    def describe_identity_store(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_identity_store(x_amz_target, request_options=request_options))

    def list_identity_stores(
        self, x_amz_target: XAmzTargetListIdentityStoresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the identity stores that you have access to. This operation returns only the identity store ID and
        Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store,
        call DescribeIdentityStore. This operation returns results in paginated form. Use the NextToken parameter to
        retrieve additional pages of results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_identity_stores(x_amz_target, request_options=request_options))

    def update_identity_store(
        self, x_amz_target: XAmzTargetUpdateIdentityStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the configuration of the specified identity store, including its network configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_identity_store(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> IdentityStoreApiWithRawResponse:
        return self._with_raw_response


class AsyncIdentityStoreApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncIdentityStoreApiWithRawResponse(client, server, auth)

    async def describe_identity_store(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_identity_store(x_amz_target, request_options=request_options)
        )

    async def list_identity_stores(
        self,
        x_amz_target: XAmzTargetListIdentityStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the identity stores that you have access to. This operation returns only the identity store ID and
        Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store,
        call DescribeIdentityStore. This operation returns results in paginated form. Use the NextToken parameter to
        retrieve additional pages of results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ValidationException AccessDeniedException InternalServerException ThrottlingException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_identity_stores(x_amz_target, request_options=request_options))

    async def update_identity_store(
        self,
        x_amz_target: XAmzTargetUpdateIdentityStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the configuration of the specified identity store, including its network configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.update_identity_store(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncIdentityStoreApiWithRawResponse:
        return self._with_raw_response


class IdentityStoreApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_identity_store(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIdentityStoreErrorBody]:
        """Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeIdentityStore"),
            headers=[
                param[XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_identity_store_error_mapper,
            request_options=request_options,
        )

    def list_identity_stores(
        self, x_amz_target: XAmzTargetListIdentityStoresOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListIdentityStoresErrorBody]:
        """Lists the identity stores that you have access to. This operation returns only the identity store ID and
        Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store,
        call DescribeIdentityStore. This operation returns results in paginated form. Use the NextToken parameter to
        retrieve additional pages of results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListIdentityStores"),
            headers=[
                param[XAmzTargetListIdentityStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_identity_stores_error_mapper,
            request_options=request_options,
        )

    def update_identity_store(
        self, x_amz_target: XAmzTargetUpdateIdentityStoreOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateIdentityStoreErrorBody]:
        """Updates the configuration of the specified identity store, including its network configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateIdentityStore"),
            headers=[
                param[XAmzTargetUpdateIdentityStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_identity_store_error_mapper,
            request_options=request_options,
        )


class AsyncIdentityStoreApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_identity_store(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeIdentityStoreErrorBody]:
        """Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network
        configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeIdentityStore"),
            headers=[
                param[XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_identity_store_error_mapper,
            request_options=request_options,
        )

    async def list_identity_stores(
        self,
        x_amz_target: XAmzTargetListIdentityStoresOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListIdentityStoresErrorBody]:
        """Lists the identity stores that you have access to. This operation returns only the identity store ID and
        Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store,
        call DescribeIdentityStore. This operation returns results in paginated form. Use the NextToken parameter to
        retrieve additional pages of results.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListIdentityStores"),
            headers=[
                param[XAmzTargetListIdentityStoresOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_identity_stores_error_mapper,
            request_options=request_options,
        )

    async def update_identity_store(
        self,
        x_amz_target: XAmzTargetUpdateIdentityStoreOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateIdentityStoreErrorBody]:
        """Updates the configuration of the specified identity store, including its network configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateIdentityStore"),
            headers=[
                param[XAmzTargetUpdateIdentityStoreOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_identity_store_error_mapper,
            request_options=request_options,
        )
