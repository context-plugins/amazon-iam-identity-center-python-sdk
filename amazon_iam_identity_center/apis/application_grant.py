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
from ..errors.delete_application_grant_error import (
    DeleteApplicationGrantErrorBody,
    delete_application_grant_error_mapper,
)
from ..errors.get_application_grant_error import GetApplicationGrantErrorBody, get_application_grant_error_mapper
from ..errors.list_application_grants_error import ListApplicationGrantsErrorBody, list_application_grants_error_mapper
from ..errors.put_application_grant_error import PutApplicationGrantErrorBody, put_application_grant_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_application_grant_api import (
    XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
)
from ..models.enums.x_amz_target_delete_application_grant import XAmzTargetDeleteApplicationGrantOrStr
from ..models.enums.x_amz_target_get_application_grant import XAmzTargetGetApplicationGrantOrStr
from ..models.enums.x_amz_target_list_application_grants import XAmzTargetListApplicationGrantsOrStr
from ..server.server import Server


class ApplicationGrant:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = ApplicationGrantWithRawResponse(client, server, auth)

    def delete_application_grant(
        self,
        x_amz_target: XAmzTargetDeleteApplicationGrantOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a grant from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_application_grant(x_amz_target, request_options=request_options))

    def get_application_grant(
        self, x_amz_target: XAmzTargetGetApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about an application grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_application_grant(x_amz_target, request_options=request_options))

    def list_application_grants(
        self, x_amz_target: XAmzTargetListApplicationGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """List the grants associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_application_grants(x_amz_target, request_options=request_options))

    def put_application_grant(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a configuration for an application to use grants. Conceptually grants are authorization to request
        actions related to tokens. This configuration will be used when parties are requesting and receiving tokens
        during the trusted identity propagation process. For more information on the IAM Identity Center supported grant
        workflows, see SAML 2.0 and OAuth 2.0. A grant is created between your applications and Identity Center instance
        which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your
        applications to gain access to Amazon Web Services resources on behalf of users. The following elements are
        within these exchanges: Requester - The application requesting access to Amazon Web Services resources. Subject
        - Typically the user that is requesting access to Amazon Web Services resources. Grant - Conceptually, a grant
        is authorization to access Amazon Web Services resources. These grants authorize token generation for
        authenticating access to the requester and for the request to make requests on behalf of the subjects. There are
        four types of grants: AuthorizationCode - Allows an application to request authorization through a series of

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_application_grant(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> ApplicationGrantWithRawResponse:
        return self._with_raw_response


class AsyncApplicationGrant:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncApplicationGrantWithRawResponse(client, server, auth)

    async def delete_application_grant(
        self,
        x_amz_target: XAmzTargetDeleteApplicationGrantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a grant from an application.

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
            await self._with_raw_response.delete_application_grant(x_amz_target, request_options=request_options)
        )

    async def get_application_grant(
        self,
        x_amz_target: XAmzTargetGetApplicationGrantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about an application grant.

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
            await self._with_raw_response.get_application_grant(x_amz_target, request_options=request_options)
        )

    async def list_application_grants(
        self,
        x_amz_target: XAmzTargetListApplicationGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """List the grants associated with an application.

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
            await self._with_raw_response.list_application_grants(x_amz_target, request_options=request_options)
        )

    async def put_application_grant(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a configuration for an application to use grants. Conceptually grants are authorization to request
        actions related to tokens. This configuration will be used when parties are requesting and receiving tokens
        during the trusted identity propagation process. For more information on the IAM Identity Center supported grant
        workflows, see SAML 2.0 and OAuth 2.0. A grant is created between your applications and Identity Center instance
        which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your
        applications to gain access to Amazon Web Services resources on behalf of users. The following elements are
        within these exchanges: Requester - The application requesting access to Amazon Web Services resources. Subject
        - Typically the user that is requesting access to Amazon Web Services resources. Grant - Conceptually, a grant
        is authorization to access Amazon Web Services resources. These grants authorize token generation for
        authenticating access to the requester and for the request to make requests on behalf of the subjects. There are
        four types of grants: AuthorizationCode - Allows an application to request authorization through a series of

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
            await self._with_raw_response.put_application_grant(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncApplicationGrantWithRawResponse:
        return self._with_raw_response


class ApplicationGrantWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def delete_application_grant(
        self,
        x_amz_target: XAmzTargetDeleteApplicationGrantOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationGrantErrorBody]:
        """Deletes a grant from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationGrant"),
            headers=[
                param[XAmzTargetDeleteApplicationGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_application_grant_error_mapper,
            request_options=request_options,
        )

    def get_application_grant(
        self, x_amz_target: XAmzTargetGetApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetApplicationGrantErrorBody]:
        """Retrieves details about an application grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationGrant"),
            headers=[
                param[XAmzTargetGetApplicationGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_grant_error_mapper,
            request_options=request_options,
        )

    def list_application_grants(
        self, x_amz_target: XAmzTargetListApplicationGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListApplicationGrantsErrorBody]:
        """List the grants associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationGrants"),
            headers=[
                param[XAmzTargetListApplicationGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_grants_error_mapper,
            request_options=request_options,
        )

    def put_application_grant(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationGrantErrorBody]:
        """Creates a configuration for an application to use grants. Conceptually grants are authorization to request
        actions related to tokens. This configuration will be used when parties are requesting and receiving tokens
        during the trusted identity propagation process. For more information on the IAM Identity Center supported grant
        workflows, see SAML 2.0 and OAuth 2.0. A grant is created between your applications and Identity Center instance
        which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your
        applications to gain access to Amazon Web Services resources on behalf of users. The following elements are
        within these exchanges: Requester - The application requesting access to Amazon Web Services resources. Subject
        - Typically the user that is requesting access to Amazon Web Services resources. Grant - Conceptually, a grant
        is authorization to access Amazon Web Services resources. These grants authorize token generation for
        authenticating access to the requester and for the request to make requests on behalf of the subjects. There are
        four types of grants: AuthorizationCode - Allows an application to request authorization through a series of

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationGrant"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_application_grant_error_mapper,
            request_options=request_options,
        )


class AsyncApplicationGrantWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def delete_application_grant(
        self,
        x_amz_target: XAmzTargetDeleteApplicationGrantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteApplicationGrantErrorBody]:
        """Deletes a grant from an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteApplicationGrant"),
            headers=[
                param[XAmzTargetDeleteApplicationGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_application_grant_error_mapper,
            request_options=request_options,
        )

    async def get_application_grant(
        self,
        x_amz_target: XAmzTargetGetApplicationGrantOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationGrantErrorBody]:
        """Retrieves details about an application grant.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationGrant"),
            headers=[
                param[XAmzTargetGetApplicationGrantOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_grant_error_mapper,
            request_options=request_options,
        )

    async def list_application_grants(
        self,
        x_amz_target: XAmzTargetListApplicationGrantsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationGrantsErrorBody]:
        """List the grants associated with an application.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationGrants"),
            headers=[
                param[XAmzTargetListApplicationGrantsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_grants_error_mapper,
            request_options=request_options,
        )

    async def put_application_grant(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationGrantErrorBody]:
        """Creates a configuration for an application to use grants. Conceptually grants are authorization to request
        actions related to tokens. This configuration will be used when parties are requesting and receiving tokens
        during the trusted identity propagation process. For more information on the IAM Identity Center supported grant
        workflows, see SAML 2.0 and OAuth 2.0. A grant is created between your applications and Identity Center instance
        which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your
        applications to gain access to Amazon Web Services resources on behalf of users. The following elements are
        within these exchanges: Requester - The application requesting access to Amazon Web Services resources. Subject
        - Typically the user that is requesting access to Amazon Web Services resources. Grant - Conceptually, a grant
        is authorization to access Amazon Web Services resources. These grants authorize token generation for
        authenticating access to the requester and for the request to make requests on behalf of the subjects. There are
        four types of grants: AuthorizationCode - Allows an application to request authorization through a series of

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationGrant"),
            headers=[
                param[XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_application_grant_error_mapper,
            request_options=request_options,
        )
