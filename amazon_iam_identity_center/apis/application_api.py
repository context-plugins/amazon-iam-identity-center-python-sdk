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
from ..errors.create_application_error import CreateApplicationErrorBody, create_application_error_mapper
from ..errors.delete_application_error import DeleteApplicationErrorBody, delete_application_error_mapper
from ..errors.describe_application_error import DescribeApplicationErrorBody, describe_application_error_mapper
from ..errors.list_applications_error import ListApplicationsErrorBody, list_applications_error_mapper
from ..errors.update_application_error import UpdateApplicationErrorBody, update_application_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_application_api import XAmzTargetAwsSingleSignOnApplicationApiOrStr
from ..models.enums.x_amz_target_delete_application import XAmzTargetDeleteApplicationOrStr
from ..models.enums.x_amz_target_describe_application import XAmzTargetDescribeApplicationOrStr
from ..models.enums.x_amz_target_list_applications import XAmzTargetListApplicationsOrStr
from ..models.enums.x_amz_target_update_application import XAmzTargetUpdateApplicationOrStr
from ..server.server import Server


class ApplicationApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationApiWithRawResponse(client, server, auth)

    def create_application(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider.
        This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed
        applications. To learn how to create an Amazon Web Services managed application, see the application user guide.
        You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See
        Setting up customer managed SAML 2.0 applications. For more information on these application types, see Amazon
        Web Services managed applications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    def delete_application(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the association with the application. The connected service resource still exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    def describe_application(
        self, x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the details of an application associated with an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_application(x_amz_target, request_options=request_options))

    def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all applications associated with the instance of IAM Identity Center. When listing applications for an
        organization instance in the management account, member accounts must use the applicationAccount parameter to
        filter the list to only applications created from that account. When listing applications for an account
        instance in the same member account, a filter is not required.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    def update_application(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates application properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationApiWithRawResponse:
        return self._with_raw_response


class AsyncApplicationApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationApiWithRawResponse(client, server, auth)

    async def create_application(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider.
        This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed
        applications. To learn how to create an Amazon Web Services managed application, see the application user guide.
        You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See
        Setting up customer managed SAML 2.0 applications. For more information on these application types, see Amazon
        Web Services managed applications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_application(x_amz_target, request_options=request_options))

    async def delete_application(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the association with the application. The connected service resource still exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_application(x_amz_target, request_options=request_options))

    async def describe_application(
        self,
        x_amz_target: XAmzTargetDescribeApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the details of an application associated with an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_application(x_amz_target, request_options=request_options))

    async def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all applications associated with the instance of IAM Identity Center. When listing applications for an
        organization instance in the management account, member accounts must use the applicationAccount parameter to
        filter the list to only applications created from that account. When listing applications for an account
        instance in the same member account, a filter is not required.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_applications(x_amz_target, request_options=request_options))

    async def update_application(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates application properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_application(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncApplicationApiWithRawResponse:
        return self._with_raw_response


class ApplicationApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationErrorBody]:
        """Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider.
        This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed
        applications. To learn how to create an Amazon Web Services managed application, see the application user guide.
        You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See
        Setting up customer managed SAML 2.0 applications. For more information on these application types, see Amazon
        Web Services managed applications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplication"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    def delete_application(
        self, x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
        """Deletes the association with the application. The connected service resource still exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    def describe_application(
        self, x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeApplicationErrorBody]:
        """Retrieves the details of an application associated with an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplication"),
            headers=[
                param[XAmzTargetDescribeApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_application_error_mapper,
            request_options=request_options,
        )

    def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
        """Lists all applications associated with the instance of IAM Identity Center. When listing applications for an
        organization instance in the management account, member accounts must use the applicationAccount parameter to
        filter the list to only applications created from that account. When listing applications for an account
        instance in the same member account, a filter is not required.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    def update_application(
        self, x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
        """Updates application properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationErrorBody]:
        """Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider.
        This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed
        applications. To learn how to create an Amazon Web Services managed application, see the application user guide.
        You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See
        Setting up customer managed SAML 2.0 applications. For more information on these application types, see Amazon
        Web Services managed applications.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplication"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_application_error_mapper,
            request_options=request_options,
        )

    async def delete_application(
        self,
        x_amz_target: XAmzTargetDeleteApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationErrorBody]:
        """Deletes the association with the application. The connected service resource still exists.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplication"),
            headers=[
                param[XAmzTargetDeleteApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_error_mapper,
            request_options=request_options,
        )

    async def describe_application(
        self,
        x_amz_target: XAmzTargetDescribeApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationErrorBody]:
        """Retrieves the details of an application associated with an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplication"),
            headers=[
                param[XAmzTargetDescribeApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_application_error_mapper,
            request_options=request_options,
        )

    async def list_applications(
        self, x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationsErrorBody]:
        """Lists all applications associated with the instance of IAM Identity Center. When listing applications for an
        organization instance in the management account, member accounts must use the applicationAccount parameter to
        filter the list to only applications created from that account. When listing applications for an account
        instance in the same member account, a filter is not required.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplications"),
            headers=[
                param[XAmzTargetListApplicationsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_applications_error_mapper,
            request_options=request_options,
        )

    async def update_application(
        self,
        x_amz_target: XAmzTargetUpdateApplicationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateApplicationErrorBody]:
        """Updates application properties.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateApplication"),
            headers=[
                param[XAmzTargetUpdateApplicationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_application_error_mapper,
            request_options=request_options,
        )
