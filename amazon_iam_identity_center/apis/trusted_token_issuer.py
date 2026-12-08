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
from ..errors.create_trusted_token_issuer_error import (
    CreateTrustedTokenIssuerErrorBody,
    create_trusted_token_issuer_error_mapper,
)
from ..errors.delete_trusted_token_issuer_error import (
    DeleteTrustedTokenIssuerErrorBody,
    delete_trusted_token_issuer_error_mapper,
)
from ..errors.describe_trusted_token_issuer_error import (
    DescribeTrustedTokenIssuerErrorBody,
    describe_trusted_token_issuer_error_mapper,
)
from ..errors.list_trusted_token_issuers_error import (
    ListTrustedTokenIssuersErrorBody,
    list_trusted_token_issuers_error_mapper,
)
from ..errors.update_trusted_token_issuer_error import (
    UpdateTrustedTokenIssuerErrorBody,
    update_trusted_token_issuer_error_mapper,
)
from ..models.enums.x_amz_target_aws_single_sign_on_trusted_token_issuer_api import (
    XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
)
from ..models.enums.x_amz_target_delete_trusted_token_issuer import XAmzTargetDeleteTrustedTokenIssuerOrStr
from ..models.enums.x_amz_target_describe_trusted_token_issuer import XAmzTargetDescribeTrustedTokenIssuerOrStr
from ..models.enums.x_amz_target_list_trusted_token_issuers import XAmzTargetListTrustedTokenIssuersOrStr
from ..models.enums.x_amz_target_update_trusted_token_issuer import XAmzTargetUpdateTrustedTokenIssuerOrStr
from ..server.server import Server


class TrustedTokenIssuer:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = TrustedTokenIssuerWithRawResponse(client, server, auth)

    def create_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer
        enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web
        Services. This trusted token issuer describes an external identity provider (IdP) that can generate claims or
        assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these
        tokens for authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.create_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    def delete_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a trusted token issuer configuration from an instance of IAM Identity Center. Deleting this trusted
        token issuer configuration will cause users to lose access to any applications that are configured to use the
        trusted token issuer.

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
            self._with_raw_response.delete_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    def describe_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center.
        Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and
        the destination attribute for a trusted token issuer configuration.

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
            self._with_raw_response.describe_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    def list_trusted_token_issuers(
        self,
        x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the trusted token issuers configured in an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_trusted_token_issuers(x_amz_target, request_options=request_options))

    def update_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for
        a trusted token issuer configuration. Updating this trusted token issuer configuration might cause users to lose
        access to any applications that are configured to use the trusted token issuer.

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
            self._with_raw_response.update_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> TrustedTokenIssuerWithRawResponse:
        return self._with_raw_response


class AsyncTrustedTokenIssuer:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncTrustedTokenIssuerWithRawResponse(client, server, auth)

    async def create_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer
        enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web
        Services. This trusted token issuer describes an external identity provider (IdP) that can generate claims or
        assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these
        tokens for authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    async def delete_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a trusted token issuer configuration from an instance of IAM Identity Center. Deleting this trusted
        token issuer configuration will cause users to lose access to any applications that are configured to use the
        trusted token issuer.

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
            await self._with_raw_response.delete_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    async def describe_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center.
        Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and
        the destination attribute for a trusted token issuer configuration.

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
            await self._with_raw_response.describe_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    async def list_trusted_token_issuers(
        self,
        x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the trusted token issuers configured in an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_trusted_token_issuers(x_amz_target, request_options=request_options)
        )

    async def update_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for
        a trusted token issuer configuration. Updating this trusted token issuer configuration might cause users to lose
        access to any applications that are configured to use the trusted token issuer.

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
            await self._with_raw_response.update_trusted_token_issuer(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncTrustedTokenIssuerWithRawResponse:
        return self._with_raw_response


class TrustedTokenIssuerWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrustedTokenIssuerErrorBody]:
        """Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer
        enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web
        Services. This trusted token issuer describes an external identity provider (IdP) that can generate claims or
        assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these
        tokens for authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    def delete_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustedTokenIssuerErrorBody]:
        """Deletes a trusted token issuer configuration from an instance of IAM Identity Center. Deleting this trusted
        token issuer configuration will cause users to lose access to any applications that are configured to use the
        trusted token issuer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetDeleteTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    def describe_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustedTokenIssuerErrorBody]:
        """Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center.
        Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and
        the destination attribute for a trusted token issuer configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetDescribeTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    def list_trusted_token_issuers(
        self,
        x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTrustedTokenIssuersErrorBody]:
        """Lists all the trusted token issuers configured in an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTrustedTokenIssuers"),
            headers=[
                param[XAmzTargetListTrustedTokenIssuersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_trusted_token_issuers_error_mapper,
            request_options=request_options,
        )

    def update_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTrustedTokenIssuerErrorBody]:
        """Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for
        a trusted token issuer configuration. Updating this trusted token issuer configuration might cause users to lose
        access to any applications that are configured to use the trusted token issuer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetUpdateTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )


class AsyncTrustedTokenIssuerWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateTrustedTokenIssuerErrorBody]:
        """Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer
        enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web
        Services. This trusted token issuer describes an external identity provider (IdP) that can generate claims or
        assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these
        tokens for authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    async def delete_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteTrustedTokenIssuerErrorBody]:
        """Deletes a trusted token issuer configuration from an instance of IAM Identity Center. Deleting this trusted
        token issuer configuration will cause users to lose access to any applications that are configured to use the
        trusted token issuer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetDeleteTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    async def describe_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeTrustedTokenIssuerErrorBody]:
        """Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center.
        Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and
        the destination attribute for a trusted token issuer configuration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetDescribeTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )

    async def list_trusted_token_issuers(
        self,
        x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTrustedTokenIssuersErrorBody]:
        """Lists all the trusted token issuers configured in an instance of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTrustedTokenIssuers"),
            headers=[
                param[XAmzTargetListTrustedTokenIssuersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_trusted_token_issuers_error_mapper,
            request_options=request_options,
        )

    async def update_trusted_token_issuer(
        self,
        x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateTrustedTokenIssuerErrorBody]:
        """Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for
        a trusted token issuer configuration. Updating this trusted token issuer configuration might cause users to lose
        access to any applications that are configured to use the trusted token issuer.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateTrustedTokenIssuer"),
            headers=[
                param[XAmzTargetUpdateTrustedTokenIssuerOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_trusted_token_issuer_error_mapper,
            request_options=request_options,
        )
