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
from ..errors.create_instance_error import CreateInstanceErrorBody, create_instance_error_mapper
from ..errors.delete_instance_error import DeleteInstanceErrorBody, delete_instance_error_mapper
from ..errors.describe_instance_error import DescribeInstanceErrorBody, describe_instance_error_mapper
from ..errors.list_instances2_error import ListInstances2ErrorBody, list_instances2_error_mapper
from ..errors.update_instance_error import UpdateInstanceErrorBody, update_instance_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_instance_api import XAmzTargetAwsSingleSignOnInstanceApiOrStr
from ..models.enums.x_amz_target_delete_instance import XAmzTargetDeleteInstanceOrStr
from ..models.enums.x_amz_target_describe_instance import XAmzTargetDescribeInstanceOrStr
from ..models.enums.x_amz_target_list_instances import XAmzTargetListInstancesOrStr
from ..models.enums.x_amz_target_update_instance import XAmzTargetUpdateInstanceOrStr
from ..server.server import Server


class Instance:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = InstanceWithRawResponse(client, server, auth)

    def create_instance(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed
        by Organizations or a member Amazon Web Services account in an organization. You can create only one instance
        per account and across all Amazon Web Services Regions. The CreateInstance request is rejected if the following
        apply: The instance is created within the organization management account. An instance already exists in the
        same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_instance(x_amz_target, request_options=request_options))

    def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API.
        Neither the delegated administrator nor member account can delete the organization instance, but those roles can
        delete their own instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_instance(x_amz_target, request_options=request_options))

    def describe_instance(
        self, x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of an instance of IAM Identity Center. The status can be one of the following:
        CREATE_IN_PROGRESS - The instance is in the process of being created. When the instance is ready for use,
        DescribeInstance returns the status of ACTIVE. While the instance is in the CREATE_IN_PROGRESS state, you can
        call only DescribeInstance and DeleteInstance operations. DELETE_IN_PROGRESS - The instance is being deleted.
        Returns AccessDeniedException after the delete operation completes. ACTIVE - The instance is active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.describe_instance(x_amz_target, request_options=request_options))

    def list_instances2(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_instances2(x_amz_target, request_options=request_options))

    def update_instance(
        self, x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account.
        In a single UpdateInstance request, you can perform only one of the following operations: Update the encryption
        configuration of the instance by specifying EncryptionConfiguration. Enable permission sets for the instance by
        specifying PermissionSetsEnabled. If you specify both EncryptionConfiguration and PermissionSetsEnabled in a
        request, the request returns a ValidationException. To perform both operations, call UpdateInstance separately
        for each. You can make the two calls in parallel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_instance(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> InstanceWithRawResponse:
        return self._with_raw_response


class AsyncInstance:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncInstanceWithRawResponse(client, server, auth)

    async def create_instance(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed
        by Organizations or a member Amazon Web Services account in an organization. You can create only one instance
        per account and across all Amazon Web Services Regions. The CreateInstance request is rejected if the following
        apply: The instance is created within the organization management account. An instance already exists in the
        same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_instance(x_amz_target, request_options=request_options))

    async def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API.
        Neither the delegated administrator nor member account can delete the organization instance, but those roles can
        delete their own instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_instance(x_amz_target, request_options=request_options))

    async def describe_instance(
        self, x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Returns the details of an instance of IAM Identity Center. The status can be one of the following:
        CREATE_IN_PROGRESS - The instance is in the process of being created. When the instance is ready for use,
        DescribeInstance returns the status of ACTIVE. While the instance is in the CREATE_IN_PROGRESS state, you can
        call only DescribeInstance and DeleteInstance operations. DELETE_IN_PROGRESS - The instance is being deleted.
        Returns AccessDeniedException after the delete operation completes. ACTIVE - The instance is active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.describe_instance(x_amz_target, request_options=request_options))

    async def list_instances2(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_instances2(x_amz_target, request_options=request_options))

    async def update_instance(
        self, x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account.
        In a single UpdateInstance request, you can perform only one of the following operations: Update the encryption
        configuration of the instance by specifying EncryptionConfiguration. Enable permission sets for the instance by
        specifying PermissionSetsEnabled. If you specify both EncryptionConfiguration and PermissionSetsEnabled in a
        request, the request returns a ValidationException. To perform both operations, call UpdateInstance separately
        for each. You can make the two calls in parallel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_instance(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncInstanceWithRawResponse:
        return self._with_raw_response


class InstanceWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_instance(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceErrorBody]:
        """Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed
        by Organizations or a member Amazon Web Services account in an organization. You can create only one instance
        per account and across all Amazon Web Services Regions. The CreateInstance request is rejected if the following
        apply: The instance is created within the organization management account. An instance already exists in the
        same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstance"),
            headers=[
                param[XAmzTargetAwsSingleSignOnInstanceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instance_error_mapper,
            request_options=request_options,
        )

    def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInstanceErrorBody]:
        """Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API.
        Neither the delegated administrator nor member account can delete the organization instance, but those roles can
        delete their own instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstance"),
            headers=[
                param[XAmzTargetDeleteInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    def describe_instance(
        self, x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeInstanceErrorBody]:
        """Returns the details of an instance of IAM Identity Center. The status can be one of the following:
        CREATE_IN_PROGRESS - The instance is in the process of being created. When the instance is ready for use,
        DescribeInstance returns the status of ACTIVE. While the instance is in the CREATE_IN_PROGRESS state, you can
        call only DescribeInstance and DeleteInstance operations. DELETE_IN_PROGRESS - The instance is being deleted.
        Returns AccessDeniedException after the delete operation completes. ACTIVE - The instance is active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstance"),
            headers=[
                param[XAmzTargetDescribeInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_instance_error_mapper,
            request_options=request_options,
        )

    def list_instances2(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstances2ErrorBody]:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instances2_error_mapper,
            request_options=request_options,
        )

    def update_instance(
        self, x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateInstanceErrorBody]:
        """Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account.
        In a single UpdateInstance request, you can perform only one of the following operations: Update the encryption
        configuration of the instance by specifying EncryptionConfiguration. Enable permission sets for the instance by
        specifying PermissionSetsEnabled. If you specify both EncryptionConfiguration and PermissionSetsEnabled in a
        request, the request returns a ValidationException. To perform both operations, call UpdateInstance separately
        for each. You can make the two calls in parallel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstance"),
            headers=[
                param[XAmzTargetUpdateInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_instance_error_mapper,
            request_options=request_options,
        )


class AsyncInstanceWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_instance(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceErrorBody]:
        """Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed
        by Organizations or a member Amazon Web Services account in an organization. You can create only one instance
        per account and across all Amazon Web Services Regions. The CreateInstance request is rejected if the following
        apply: The instance is created within the organization management account. An instance already exists in the
        same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstance"),
            headers=[
                param[XAmzTargetAwsSingleSignOnInstanceApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_error_mapper,
            request_options=request_options,
        )

    async def delete_instance(
        self, x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteInstanceErrorBody]:
        """Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API.
        Neither the delegated administrator nor member account can delete the organization instance, but those roles can
        delete their own instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstance"),
            headers=[
                param[XAmzTargetDeleteInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_error_mapper,
            request_options=request_options,
        )

    async def describe_instance(
        self, x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeInstanceErrorBody]:
        """Returns the details of an instance of IAM Identity Center. The status can be one of the following:
        CREATE_IN_PROGRESS - The instance is in the process of being created. When the instance is ready for use,
        DescribeInstance returns the status of ACTIVE. While the instance is in the CREATE_IN_PROGRESS state, you can
        call only DescribeInstance and DeleteInstance operations. DELETE_IN_PROGRESS - The instance is being deleted.
        Returns AccessDeniedException after the delete operation completes. ACTIVE - The instance is active.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstance"),
            headers=[
                param[XAmzTargetDescribeInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_instance_error_mapper,
            request_options=request_options,
        )

    async def list_instances2(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstances2ErrorBody]:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instances2_error_mapper,
            request_options=request_options,
        )

    async def update_instance(
        self, x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateInstanceErrorBody]:
        """Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account.
        In a single UpdateInstance request, you can perform only one of the following operations: Update the encryption
        configuration of the instance by specifying EncryptionConfiguration. Enable permission sets for the instance by
        specifying PermissionSetsEnabled. If you specify both EncryptionConfiguration and PermissionSetsEnabled in a
        request, the request returns a ValidationException. To perform both operations, call UpdateInstance separately
        for each. You can make the two calls in parallel.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstance"),
            headers=[
                param[XAmzTargetUpdateInstanceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_instance_error_mapper,
            request_options=request_options,
        )
