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
from ..errors.create_group_error import CreateGroupErrorBody, create_group_error_mapper
from ..errors.create_group_membership_error import CreateGroupMembershipErrorBody, create_group_membership_error_mapper
from ..errors.create_user_error import CreateUserErrorBody, create_user_error_mapper
from ..errors.delete_group_error import DeleteGroupErrorBody, delete_group_error_mapper
from ..errors.delete_group_membership_error import DeleteGroupMembershipErrorBody, delete_group_membership_error_mapper
from ..errors.delete_user_error import DeleteUserErrorBody, delete_user_error_mapper
from ..errors.describe_group_error import DescribeGroupErrorBody, describe_group_error_mapper
from ..errors.describe_group_membership_error import (
    DescribeGroupMembershipErrorBody,
    describe_group_membership_error_mapper,
)
from ..errors.describe_user_error import DescribeUserErrorBody, describe_user_error_mapper
from ..errors.get_group_id_error import GetGroupIdErrorBody, get_group_id_error_mapper
from ..errors.get_group_membership_id_error import GetGroupMembershipIdErrorBody, get_group_membership_id_error_mapper
from ..errors.get_user_id_error import GetUserIdErrorBody, get_user_id_error_mapper
from ..errors.is_member_in_groups_error import IsMemberInGroupsErrorBody, is_member_in_groups_error_mapper
from ..errors.list_group_memberships_error import ListGroupMembershipsErrorBody, list_group_memberships_error_mapper
from ..errors.list_group_memberships_for_member_error import (
    ListGroupMembershipsForMemberErrorBody,
    list_group_memberships_for_member_error_mapper,
)
from ..errors.list_groups_error import ListGroupsErrorBody, list_groups_error_mapper
from ..errors.list_users_error import ListUsersErrorBody, list_users_error_mapper
from ..errors.update_group_error import UpdateGroupErrorBody, update_group_error_mapper
from ..errors.update_user_error import UpdateUserErrorBody, update_user_error_mapper
from ..models.enums.x_amz_target_aws_single_sign_on_aws_sso_identity_store_api import (
    XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
)
from ..models.enums.x_amz_target_create_group import XAmzTargetCreateGroupOrStr
from ..models.enums.x_amz_target_create_group_membership import XAmzTargetCreateGroupMembershipOrStr
from ..models.enums.x_amz_target_create_user import XAmzTargetCreateUserOrStr
from ..models.enums.x_amz_target_delete_group import XAmzTargetDeleteGroupOrStr
from ..models.enums.x_amz_target_delete_group_membership import XAmzTargetDeleteGroupMembershipOrStr
from ..models.enums.x_amz_target_delete_user import XAmzTargetDeleteUserOrStr
from ..models.enums.x_amz_target_describe_group import XAmzTargetDescribeGroupOrStr
from ..models.enums.x_amz_target_describe_group_membership import XAmzTargetDescribeGroupMembershipOrStr
from ..models.enums.x_amz_target_describe_user import XAmzTargetDescribeUserOrStr
from ..models.enums.x_amz_target_get_group_id import XAmzTargetGetGroupIdOrStr
from ..models.enums.x_amz_target_get_group_membership_id import XAmzTargetGetGroupMembershipIdOrStr
from ..models.enums.x_amz_target_get_user_id import XAmzTargetGetUserIdOrStr
from ..models.enums.x_amz_target_list_group_memberships import XAmzTargetListGroupMembershipsOrStr
from ..models.enums.x_amz_target_list_group_memberships_for_member import XAmzTargetListGroupMembershipsForMemberOrStr
from ..models.enums.x_amz_target_list_groups import XAmzTargetListGroupsOrStr
from ..models.enums.x_amz_target_list_users import XAmzTargetListUsersOrStr
from ..models.enums.x_amz_target_update_group import XAmzTargetUpdateGroupOrStr
from ..models.enums.x_amz_target_update_user import XAmzTargetUpdateUserOrStr
from ..server.server import Server


class AwsSsoIdentityStore:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsSsoIdentityStoreWithRawResponse(client, server, auth)

    def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a group within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_group(x_amz_target, request_options=request_options))

    def create_group_membership(
        self, x_amz_target: XAmzTargetCreateGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a relationship between a member and a group. The following identifiers must be specified: GroupId,
        IdentityStoreId, and MemberId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_group_membership(x_amz_target, request_options=request_options))

    def create_user(
        self, x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a user within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_user(x_amz_target, request_options=request_options))

    def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Delete a group within an identity store given GroupId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_group(x_amz_target, request_options=request_options))

    def delete_group_membership(
        self, x_amz_target: XAmzTargetDeleteGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Delete a membership within a group given MembershipId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_group_membership(x_amz_target, request_options=request_options))

    def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user within an identity store given UserId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_user(x_amz_target, request_options=request_options))

    def describe_group(
        self, x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the group metadata and attributes from GroupId in an identity store. If you have access to a member
        account, you can use this API operation from the member account. For more information, see Limiting access to
        the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_group(x_amz_target, request_options=request_options))

    def describe_group_membership(
        self,
        x_amz_target: XAmzTargetDescribeGroupMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves membership metadata and attributes from MembershipId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_group_membership(x_amz_target, request_options=request_options))

    def describe_user(
        self, x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the user metadata and attributes from the UserId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_user(x_amz_target, request_options=request_options))

    def get_group_id(
        self, x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves GroupId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_group_id(x_amz_target, request_options=request_options))

    def get_group_membership_id(
        self, x_amz_target: XAmzTargetGetGroupMembershipIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the MembershipId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_group_membership_id(x_amz_target, request_options=request_options))

    def get_user_id(
        self, x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the UserId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_user_id(x_amz_target, request_options=request_options))

    def is_member_in_groups(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the user's membership in all requested groups and returns if the member exists in all queried groups.
        If you have access to a member account, you can use this API operation from the member account. For more
        information, see Limiting access to the identity store from member accounts in the IAM Identity Center User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.is_member_in_groups(x_amz_target, request_options=request_options))

    def list_group_memberships(
        self, x_amz_target: XAmzTargetListGroupMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """For the specified group in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_group_memberships(x_amz_target, request_options=request_options))

    def list_group_memberships_for_member(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """For the specified member in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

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
            self._with_raw_response.list_group_memberships_for_member(x_amz_target, request_options=request_options)
        )

    def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a
        Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action. If you have access to
        a member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_groups(x_amz_target, request_options=request_options))

    def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a
        User by the UserName attribute is deprecated. Instead, use the GetUserId API action. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_users(x_amz_target, request_options=request_options))

    def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified group metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_group(x_amz_target, request_options=request_options))

    def update_user(
        self, x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified user metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_user(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsSsoIdentityStoreWithRawResponse:
        return self._with_raw_response


class AsyncAwsSsoIdentityStore:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsSsoIdentityStoreWithRawResponse(client, server, auth)

    async def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a group within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_group(x_amz_target, request_options=request_options))

    async def create_group_membership(
        self,
        x_amz_target: XAmzTargetCreateGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a relationship between a member and a group. The following identifiers must be specified: GroupId,
        IdentityStoreId, and MemberId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_group_membership(x_amz_target, request_options=request_options)
        )

    async def create_user(
        self, x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Creates a user within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_user(x_amz_target, request_options=request_options))

    async def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Delete a group within an identity store given GroupId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_group(x_amz_target, request_options=request_options))

    async def delete_group_membership(
        self,
        x_amz_target: XAmzTargetDeleteGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Delete a membership within a group given MembershipId.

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
            await self._with_raw_response.delete_group_membership(x_amz_target, request_options=request_options)
        )

    async def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Deletes a user within an identity store given UserId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ValidationException AccessDeniedException
                InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_user(x_amz_target, request_options=request_options))

    async def describe_group(
        self, x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the group metadata and attributes from GroupId in an identity store. If you have access to a member
        account, you can use this API operation from the member account. For more information, see Limiting access to
        the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_group(x_amz_target, request_options=request_options))

    async def describe_group_membership(
        self,
        x_amz_target: XAmzTargetDescribeGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves membership metadata and attributes from MembershipId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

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
            await self._with_raw_response.describe_group_membership(x_amz_target, request_options=request_options)
        )

    async def describe_user(
        self, x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the user metadata and attributes from the UserId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_user(x_amz_target, request_options=request_options))

    async def get_group_id(
        self, x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves GroupId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_group_id(x_amz_target, request_options=request_options))

    async def get_group_membership_id(
        self,
        x_amz_target: XAmzTargetGetGroupMembershipIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the MembershipId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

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
            await self._with_raw_response.get_group_membership_id(x_amz_target, request_options=request_options)
        )

    async def get_user_id(
        self, x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves the UserId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_user_id(x_amz_target, request_options=request_options))

    async def is_member_in_groups(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Checks the user's membership in all requested groups and returns if the member exists in all queried groups.
        If you have access to a member account, you can use this API operation from the member account. For more
        information, see Limiting access to the identity store from member accounts in the IAM Identity Center User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.is_member_in_groups(x_amz_target, request_options=request_options))

    async def list_group_memberships(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For the specified group in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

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
            await self._with_raw_response.list_group_memberships(x_amz_target, request_options=request_options)
        )

    async def list_group_memberships_for_member(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """For the specified member in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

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
            await self._with_raw_response.list_group_memberships_for_member(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a
        Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action. If you have access to
        a member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_groups(x_amz_target, request_options=request_options))

    async def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a
        User by the UserName attribute is deprecated. Instead, use the GetUserId API action. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ResourceNotFoundException ValidationException AccessDeniedException InternalServerException
                ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_users(x_amz_target, request_options=request_options))

    async def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified group metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_group(x_amz_target, request_options=request_options))

    async def update_user(
        self, x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Updates the specified user metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: ConflictException ResourceNotFoundException ServiceQuotaExceededException ValidationException
                AccessDeniedException InternalServerException ThrottlingException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.update_user(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncAwsSsoIdentityStoreWithRawResponse:
        return self._with_raw_response


class AwsSsoIdentityStoreWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a group within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateGroup"),
            headers=[
                param[XAmzTargetCreateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    def create_group_membership(
        self, x_amz_target: XAmzTargetCreateGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGroupMembershipErrorBody]:
        """Creates a relationship between a member and a group. The following identifiers must be specified: GroupId,
        IdentityStoreId, and MemberId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateGroupMembership"),
            headers=[
                param[XAmzTargetCreateGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_group_membership_error_mapper,
            request_options=request_options,
        )

    def create_user(
        self, x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserErrorBody]:
        """Creates a user within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateUser"),
            headers=[
                param[XAmzTargetCreateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Delete a group within an identity store given GroupId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteGroup"),
            headers=[
                param[XAmzTargetDeleteGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    def delete_group_membership(
        self, x_amz_target: XAmzTargetDeleteGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGroupMembershipErrorBody]:
        """Delete a membership within a group given MembershipId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteGroupMembership"),
            headers=[
                param[XAmzTargetDeleteGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_group_membership_error_mapper,
            request_options=request_options,
        )

    def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes a user within an identity store given UserId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteUser"),
            headers=[
                param[XAmzTargetDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    def describe_group(
        self, x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGroupErrorBody]:
        """Retrieves the group metadata and attributes from GroupId in an identity store. If you have access to a member
        account, you can use this API operation from the member account. For more information, see Limiting access to
        the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeGroup"),
            headers=[
                param[XAmzTargetDescribeGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_group_error_mapper,
            request_options=request_options,
        )

    def describe_group_membership(
        self,
        x_amz_target: XAmzTargetDescribeGroupMembershipOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGroupMembershipErrorBody]:
        """Retrieves membership metadata and attributes from MembershipId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api(
                "/#DescribeGroupMembership"
            ),
            headers=[
                param[XAmzTargetDescribeGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_group_membership_error_mapper,
            request_options=request_options,
        )

    def describe_user(
        self, x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeUserErrorBody]:
        """Retrieves the user metadata and attributes from the UserId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeUser"),
            headers=[
                param[XAmzTargetDescribeUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    def get_group_id(
        self, x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGroupIdErrorBody]:
        """Retrieves GroupId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetGroupId"),
            headers=[
                param[XAmzTargetGetGroupIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_group_id_error_mapper,
            request_options=request_options,
        )

    def get_group_membership_id(
        self, x_amz_target: XAmzTargetGetGroupMembershipIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGroupMembershipIdErrorBody]:
        """Retrieves the MembershipId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetGroupMembershipId"),
            headers=[
                param[XAmzTargetGetGroupMembershipIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_group_membership_id_error_mapper,
            request_options=request_options,
        )

    def get_user_id(
        self, x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserIdErrorBody]:
        """Retrieves the UserId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetUserId"),
            headers=[
                param[XAmzTargetGetUserIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_user_id_error_mapper,
            request_options=request_options,
        )

    def is_member_in_groups(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IsMemberInGroupsErrorBody]:
        """Checks the user's membership in all requested groups and returns if the member exists in all queried groups.
        If you have access to a member account, you can use this API operation from the member account. For more
        information, see Limiting access to the identity store from member accounts in the IAM Identity Center User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#IsMemberInGroups"),
            headers=[
                param[XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=is_member_in_groups_error_mapper,
            request_options=request_options,
        )

    def list_group_memberships(
        self, x_amz_target: XAmzTargetListGroupMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGroupMembershipsErrorBody]:
        """For the specified group in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListGroupMemberships"),
            headers=[
                param[XAmzTargetListGroupMembershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_group_memberships_error_mapper,
            request_options=request_options,
        )

    def list_group_memberships_for_member(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupMembershipsForMemberErrorBody]:
        """For the specified member in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api(
                "/#ListGroupMembershipsForMember"
            ),
            headers=[
                param[XAmzTargetListGroupMembershipsForMemberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_group_memberships_for_member_error_mapper,
            request_options=request_options,
        )

    def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a
        Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action. If you have access to
        a member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListGroups"),
            headers=[
                param[XAmzTargetListGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a
        User by the UserName attribute is deprecated. Instead, use the GetUserId API action. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListUsers"),
            headers=[
                param[XAmzTargetListUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Updates the specified group metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateGroup"),
            headers=[
                param[XAmzTargetUpdateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    def update_user(
        self, x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserErrorBody]:
        """Updates the specified user metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateUser"),
            headers=[
                param[XAmzTargetUpdateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )


class AsyncAwsSsoIdentityStoreWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_group(
        self, x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateGroupErrorBody]:
        """Creates a group within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateGroup"),
            headers=[
                param[XAmzTargetCreateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_group_error_mapper,
            request_options=request_options,
        )

    async def create_group_membership(
        self,
        x_amz_target: XAmzTargetCreateGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateGroupMembershipErrorBody]:
        """Creates a relationship between a member and a group. The following identifiers must be specified: GroupId,
        IdentityStoreId, and MemberId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateGroupMembership"),
            headers=[
                param[XAmzTargetCreateGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_group_membership_error_mapper,
            request_options=request_options,
        )

    async def create_user(
        self, x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreateUserErrorBody]:
        """Creates a user within the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#CreateUser"),
            headers=[
                param[XAmzTargetCreateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_user_error_mapper,
            request_options=request_options,
        )

    async def delete_group(
        self, x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteGroupErrorBody]:
        """Delete a group within an identity store given GroupId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteGroup"),
            headers=[
                param[XAmzTargetDeleteGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_group_error_mapper,
            request_options=request_options,
        )

    async def delete_group_membership(
        self,
        x_amz_target: XAmzTargetDeleteGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteGroupMembershipErrorBody]:
        """Delete a membership within a group given MembershipId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteGroupMembership"),
            headers=[
                param[XAmzTargetDeleteGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_group_membership_error_mapper,
            request_options=request_options,
        )

    async def delete_user(
        self, x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeleteUserErrorBody]:
        """Deletes a user within an identity store given UserId.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DeleteUser"),
            headers=[
                param[XAmzTargetDeleteUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_user_error_mapper,
            request_options=request_options,
        )

    async def describe_group(
        self, x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeGroupErrorBody]:
        """Retrieves the group metadata and attributes from GroupId in an identity store. If you have access to a member
        account, you can use this API operation from the member account. For more information, see Limiting access to
        the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeGroup"),
            headers=[
                param[XAmzTargetDescribeGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_group_error_mapper,
            request_options=request_options,
        )

    async def describe_group_membership(
        self,
        x_amz_target: XAmzTargetDescribeGroupMembershipOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeGroupMembershipErrorBody]:
        """Retrieves membership metadata and attributes from MembershipId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api(
                "/#DescribeGroupMembership"
            ),
            headers=[
                param[XAmzTargetDescribeGroupMembershipOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_group_membership_error_mapper,
            request_options=request_options,
        )

    async def describe_user(
        self, x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeUserErrorBody]:
        """Retrieves the user metadata and attributes from the UserId in an identity store. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#DescribeUser"),
            headers=[
                param[XAmzTargetDescribeUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_user_error_mapper,
            request_options=request_options,
        )

    async def get_group_id(
        self, x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetGroupIdErrorBody]:
        """Retrieves GroupId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetGroupId"),
            headers=[
                param[XAmzTargetGetGroupIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_group_id_error_mapper,
            request_options=request_options,
        )

    async def get_group_membership_id(
        self,
        x_amz_target: XAmzTargetGetGroupMembershipIdOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetGroupMembershipIdErrorBody]:
        """Retrieves the MembershipId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetGroupMembershipId"),
            headers=[
                param[XAmzTargetGetGroupMembershipIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_group_membership_id_error_mapper,
            request_options=request_options,
        )

    async def get_user_id(
        self, x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetUserIdErrorBody]:
        """Retrieves the UserId in an identity store. If you have access to a member account, you can use this API
        operation from the member account. For more information, see Limiting access to the identity store from member
        accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#GetUserId"),
            headers=[
                param[XAmzTargetGetUserIdOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_user_id_error_mapper,
            request_options=request_options,
        )

    async def is_member_in_groups(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, IsMemberInGroupsErrorBody]:
        """Checks the user's membership in all requested groups and returns if the member exists in all queried groups.
        If you have access to a member account, you can use this API operation from the member account. For more
        information, see Limiting access to the identity store from member accounts in the IAM Identity Center User
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#IsMemberInGroups"),
            headers=[
                param[XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=is_member_in_groups_error_mapper,
            request_options=request_options,
        )

    async def list_group_memberships(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupMembershipsErrorBody]:
        """For the specified group in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListGroupMemberships"),
            headers=[
                param[XAmzTargetListGroupMembershipsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_group_memberships_error_mapper,
            request_options=request_options,
        )

    async def list_group_memberships_for_member(
        self,
        x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListGroupMembershipsForMemberErrorBody]:
        """For the specified member in the specified identity store, returns the list of all GroupMembership objects and
        returns results in paginated form. If you have access to a member account, you can use this API operation from
        the member account. For more information, see Limiting access to the identity store from member accounts in the
        IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api(
                "/#ListGroupMembershipsForMember"
            ),
            headers=[
                param[XAmzTargetListGroupMembershipsForMemberOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_group_memberships_for_member_error_mapper,
            request_options=request_options,
        )

    async def list_groups(
        self, x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListGroupsErrorBody]:
        """Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a
        Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action. If you have access to
        a member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListGroups"),
            headers=[
                param[XAmzTargetListGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_groups_error_mapper,
            request_options=request_options,
        )

    async def list_users(
        self, x_amz_target: XAmzTargetListUsersOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListUsersErrorBody]:
        """Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a
        User by the UserName attribute is deprecated. Instead, use the GetUserId API action. If you have access to a
        member account, you can use this API operation from the member account. For more information, see Limiting
        access to the identity store from member accounts in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#ListUsers"),
            headers=[
                param[XAmzTargetListUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_users_error_mapper,
            request_options=request_options,
        )

    async def update_group(
        self, x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateGroupErrorBody]:
        """Updates the specified group metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateGroup"),
            headers=[
                param[XAmzTargetUpdateGroupOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_group_error_mapper,
            request_options=request_options,
        )

    async def update_user(
        self, x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdateUserErrorBody]:
        """Updates the specified user metadata and attributes in the specified identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_aws_single_sign_on_aws_sso_identity_store_api("/#UpdateUser"),
            headers=[
                param[XAmzTargetUpdateUserOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_user_error_mapper,
            request_options=request_options,
        )
