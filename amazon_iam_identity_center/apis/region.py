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
from ..errors.add_region_error import AddRegionErrorBody, add_region_error_mapper
from ..errors.describe_region_error import DescribeRegionErrorBody, describe_region_error_mapper
from ..errors.list_regions_error import ListRegionsErrorBody, list_regions_error_mapper
from ..errors.remove_region_error import RemoveRegionErrorBody, remove_region_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_region_api import XAmzTargetAwsSingleSignOnRegionApiOrStr
from ..models.enums.x_amz_target_describe_region import XAmzTargetDescribeRegionOrStr
from ..models.enums.x_amz_target_list_regions import XAmzTargetListRegionsOrStr
from ..models.enums.x_amz_target_remove_region import XAmzTargetRemoveRegionOrStr
from ..server.server import Server


class Region:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = RegionWithRawResponse(client, server, auth)

    def add_region(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to
        replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and
        changes to ACTIVE when the workflow completes. To use this operation, your IAM Identity Center instance and the
        target Region must meet the requirements described in the IAM Identity Center User Guide. The following actions
        are related to AddRegion: RemoveRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_region(x_amz_target, request_options=request_options))

    def describe_region(
        self, x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the
        Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is
        the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center
        instance. The following actions are related to DescribeRegion: AddRegion RemoveRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_region(x_amz_target, request_options=request_options))

    def list_regions(
        self, x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or
        removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status. The following actions are
        related to ListRegions: AddRegion RemoveRegion DescribeRegion

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_regions(x_amz_target, request_options=request_options))

    def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous
        workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set
        to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the
        primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can
        be in progress. The following actions are related to RemoveRegion: AddRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_region(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> RegionWithRawResponse:
        return self._with_raw_response


class AsyncRegion:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncRegionWithRawResponse(client, server, auth)

    async def add_region(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to
        replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and
        changes to ACTIVE when the workflow completes. To use this operation, your IAM Identity Center instance and the
        target Region must meet the requirements described in the IAM Identity Center User Guide. The following actions
        are related to AddRegion: RemoveRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ServiceQuotaExceededException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_region(x_amz_target, request_options=request_options))

    async def describe_region(
        self, x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the
        Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is
        the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center
        instance. The following actions are related to DescribeRegion: AddRegion RemoveRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_region(x_amz_target, request_options=request_options))

    async def list_regions(
        self, x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or
        removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status. The following actions are
        related to ListRegions: AddRegion RemoveRegion DescribeRegion

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_regions(x_amz_target, request_options=request_options))

    async def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous
        workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set
        to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the
        primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can
        be in progress. The following actions are related to RemoveRegion: AddRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_region(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncRegionWithRawResponse:
        return self._with_raw_response


class RegionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_region(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddRegionErrorBody]:
        """Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to
        replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and
        changes to ACTIVE when the workflow completes. To use this operation, your IAM Identity Center instance and the
        target Region must meet the requirements described in the IAM Identity Center User Guide. The following actions
        are related to AddRegion: RemoveRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddRegion"),
            headers=[
                param[XAmzTargetAwsSingleSignOnRegionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_region_error_mapper,
            request_options=request_options,
        )

    def describe_region(
        self, x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegionErrorBody]:
        """Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the
        Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is
        the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center
        instance. The following actions are related to DescribeRegion: AddRegion RemoveRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegion"),
            headers=[
                param[XAmzTargetDescribeRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_region_error_mapper,
            request_options=request_options,
        )

    def list_regions(
        self, x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRegionsErrorBody]:
        """Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or
        removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status. The following actions are
        related to ListRegions: AddRegion RemoveRegion DescribeRegion

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRegions"),
            headers=[
                param[XAmzTargetListRegionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_regions_error_mapper,
            request_options=request_options,
        )

    def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveRegionErrorBody]:
        """Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous
        workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set
        to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the
        primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can
        be in progress. The following actions are related to RemoveRegion: AddRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveRegion"),
            headers=[
                param[XAmzTargetRemoveRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_region_error_mapper,
            request_options=request_options,
        )


class AsyncRegionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_region(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AddRegionErrorBody]:
        """Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to
        replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and
        changes to ACTIVE when the workflow completes. To use this operation, your IAM Identity Center instance and the
        target Region must meet the requirements described in the IAM Identity Center User Guide. The following actions
        are related to AddRegion: RemoveRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AddRegion"),
            headers=[
                param[XAmzTargetAwsSingleSignOnRegionApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_region_error_mapper,
            request_options=request_options,
        )

    async def describe_region(
        self, x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeRegionErrorBody]:
        """Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the
        Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is
        the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center
        instance. The following actions are related to DescribeRegion: AddRegion RemoveRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeRegion"),
            headers=[
                param[XAmzTargetDescribeRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_region_error_mapper,
            request_options=request_options,
        )

    async def list_regions(
        self, x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListRegionsErrorBody]:
        """Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or
        removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status. The following actions are
        related to ListRegions: AddRegion RemoveRegion DescribeRegion

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListRegions"),
            headers=[
                param[XAmzTargetListRegionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_regions_error_mapper,
            request_options=request_options,
        )

    async def remove_region(
        self, x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveRegionErrorBody]:
        """Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous
        workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set
        to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the
        primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can
        be in progress. The following actions are related to RemoveRegion: AddRegion DescribeRegion ListRegions

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#RemoveRegion"),
            headers=[
                param[XAmzTargetRemoveRegionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_region_error_mapper,
            request_options=request_options,
        )
