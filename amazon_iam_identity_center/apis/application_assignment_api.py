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
from ..errors.create_application_assignment_error import (
    CreateApplicationAssignmentErrorBody,
    create_application_assignment_error_mapper,
)
from ..errors.delete_application_assignment_error import (
    DeleteApplicationAssignmentErrorBody,
    delete_application_assignment_error_mapper,
)
from ..errors.describe_application_assignment_error import (
    DescribeApplicationAssignmentErrorBody,
    describe_application_assignment_error_mapper,
)
from ..errors.list_application_assignments_error import (
    ListApplicationAssignmentsErrorBody,
    list_application_assignments_error_mapper,
)
from ..errors.list_application_assignments_for_principal_error import (
    ListApplicationAssignmentsForPrincipalErrorBody,
    list_application_assignments_for_principal_error_mapper,
)
from ..models.enums.x_amz_target_aws_single_sign_on_application_assignment_api import (
    XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
)
from ..models.enums.x_amz_target_delete_application_assignment import XAmzTargetDeleteApplicationAssignmentOrStr
from ..models.enums.x_amz_target_describe_application_assignment import XAmzTargetDescribeApplicationAssignmentOrStr
from ..models.enums.x_amz_target_list_application_assignments import XAmzTargetListApplicationAssignmentsOrStr
from ..models.enums.x_amz_target_list_application_assignments_for_principal import (
    XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
)
from ..server.server import Server


class ApplicationAssignmentApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationAssignmentApiWithRawResponse(client, server, auth)

    def create_application_assignment(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Grant application access to a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_application_assignment(x_amz_target, request_options=request_options)
        )

    def delete_application_assignment(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Revoke application access to an application by deleting application assignments for a user or group.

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
            self._with_raw_response.delete_application_assignment(x_amz_target, request_options=request_options)
        )

    def describe_application_assignment(
        self,
        x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct
        assignment to the application, the user may still have access to the application through a group. Therefore,
        don’t use this API to test access to an application for a user. Instead use
        ListApplicationAssignmentsForPrincipal.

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
            self._with_raw_response.describe_application_assignment(x_amz_target, request_options=request_options)
        )

    def list_application_assignments(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists Amazon Web Services account users that are assigned to an application.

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
            self._with_raw_response.list_application_assignments(x_amz_target, request_options=request_options)
        )

    def list_application_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the applications to which a specified principal is assigned. You must provide a filter when calling
        this action from a member account against your organization instance of IAM Identity Center. A filter is not
        required when called from the management account against an organization instance of IAM Identity Center, or
        from a member account against an account instance of IAM Identity Center in the same account.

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
            self._with_raw_response.list_application_assignments_for_principal(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ApplicationAssignmentApiWithRawResponse:
        return self._with_raw_response


class AsyncApplicationAssignmentApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationAssignmentApiWithRawResponse(client, server, auth)

    async def create_application_assignment(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Grant application access to a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_application_assignment(x_amz_target, request_options=request_options)
        )

    async def delete_application_assignment(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Revoke application access to an application by deleting application assignments for a user or group.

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
            await self._with_raw_response.delete_application_assignment(x_amz_target, request_options=request_options)
        )

    async def describe_application_assignment(
        self,
        x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct
        assignment to the application, the user may still have access to the application through a group. Therefore,
        don’t use this API to test access to an application for a user. Instead use
        ListApplicationAssignmentsForPrincipal.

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
            await self._with_raw_response.describe_application_assignment(x_amz_target, request_options=request_options)
        )

    async def list_application_assignments(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists Amazon Web Services account users that are assigned to an application.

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
            await self._with_raw_response.list_application_assignments(x_amz_target, request_options=request_options)
        )

    async def list_application_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the applications to which a specified principal is assigned. You must provide a filter when calling
        this action from a member account against your organization instance of IAM Identity Center. A filter is not
        required when called from the management account against an organization instance of IAM Identity Center, or
        from a member account against an account instance of IAM Identity Center in the same account.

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
            await self._with_raw_response.list_application_assignments_for_principal(
                x_amz_target, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncApplicationAssignmentApiWithRawResponse:
        return self._with_raw_response


class ApplicationAssignmentApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_application_assignment(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationAssignmentErrorBody]:
        """Grant application access to a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplicationAssignment"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_application_assignment_error_mapper,
            request_options=request_options,
        )

    def delete_application_assignment(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAssignmentErrorBody]:
        """Revoke application access to an application by deleting application assignments for a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAssignment"),
            headers=[
                param[XAmzTargetDeleteApplicationAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_assignment_error_mapper,
            request_options=request_options,
        )

    def describe_application_assignment(
        self,
        x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationAssignmentErrorBody]:
        """Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct
        assignment to the application, the user may still have access to the application through a group. Therefore,
        don’t use this API to test access to an application for a user. Instead use
        ListApplicationAssignmentsForPrincipal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicationAssignment"),
            headers=[
                param[XAmzTargetDescribeApplicationAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_application_assignment_error_mapper,
            request_options=request_options,
        )

    def list_application_assignments(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAssignmentsErrorBody]:
        """Lists Amazon Web Services account users that are assigned to an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAssignments"),
            headers=[
                param[XAmzTargetListApplicationAssignmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_assignments_error_mapper,
            request_options=request_options,
        )

    def list_application_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAssignmentsForPrincipalErrorBody]:
        """Lists the applications to which a specified principal is assigned. You must provide a filter when calling
        this action from a member account against your organization instance of IAM Identity Center. A filter is not
        required when called from the management account against an organization instance of IAM Identity Center, or
        from a member account against an account instance of IAM Identity Center in the same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAssignmentsForPrincipal"),
            headers=[
                param[XAmzTargetListApplicationAssignmentsForPrincipalOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_assignments_for_principal_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationAssignmentApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_application_assignment(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateApplicationAssignmentErrorBody]:
        """Grant application access to a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateApplicationAssignment"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_application_assignment_error_mapper,
            request_options=request_options,
        )

    async def delete_application_assignment(
        self,
        x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationAssignmentErrorBody]:
        """Revoke application access to an application by deleting application assignments for a user or group.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationAssignment"),
            headers=[
                param[XAmzTargetDeleteApplicationAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_assignment_error_mapper,
            request_options=request_options,
        )

    async def describe_application_assignment(
        self,
        x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationAssignmentErrorBody]:
        """Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct
        assignment to the application, the user may still have access to the application through a group. Therefore,
        don’t use this API to test access to an application for a user. Instead use
        ListApplicationAssignmentsForPrincipal.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicationAssignment"),
            headers=[
                param[XAmzTargetDescribeApplicationAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_application_assignment_error_mapper,
            request_options=request_options,
        )

    async def list_application_assignments(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAssignmentsErrorBody]:
        """Lists Amazon Web Services account users that are assigned to an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAssignments"),
            headers=[
                param[XAmzTargetListApplicationAssignmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_assignments_error_mapper,
            request_options=request_options,
        )

    async def list_application_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationAssignmentsForPrincipalErrorBody]:
        """Lists the applications to which a specified principal is assigned. You must provide a filter when calling
        this action from a member account against your organization instance of IAM Identity Center. A filter is not
        required when called from the management account against an organization instance of IAM Identity Center, or
        from a member account against an account instance of IAM Identity Center in the same account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationAssignmentsForPrincipal"),
            headers=[
                param[XAmzTargetListApplicationAssignmentsForPrincipalOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_assignments_for_principal_error_mapper,
            request_options=request_options,
        )
