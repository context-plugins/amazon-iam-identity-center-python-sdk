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
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.create_token_error import CreateTokenErrorBody, create_token_error_mapper
from ..errors.create_token_with_iam_error import CreateTokenWithIamErrorBody, create_token_with_iam_error_mapper
from ..errors.describe_application_provider_error import (
    DescribeApplicationProviderErrorBody,
    describe_application_provider_error_mapper,
)
from ..errors.get_application_assignment_configuration_error import (
    GetApplicationAssignmentConfigurationErrorBody,
    get_application_assignment_configuration_error_mapper,
)
from ..errors.get_application_session_configuration_error import (
    GetApplicationSessionConfigurationErrorBody,
    get_application_session_configuration_error_mapper,
)
from ..errors.get_role_credentials_error import GetRoleCredentialsErrorBody, get_role_credentials_error_mapper
from ..errors.is_member_in_groups2_error import IsMemberInGroups2ErrorBody, is_member_in_groups2_error_mapper
from ..errors.list_account_assignments_for_principal_error import (
    ListAccountAssignmentsForPrincipalErrorBody,
    list_account_assignments_for_principal_error_mapper,
)
from ..errors.list_account_roles_error import ListAccountRolesErrorBody, list_account_roles_error_mapper
from ..errors.list_accounts_error import ListAccountsErrorBody, list_accounts_error_mapper
from ..errors.list_application_providers_error import (
    ListApplicationProvidersErrorBody,
    list_application_providers_error_mapper,
)
from ..errors.logout_error import LogoutErrorBody, logout_error_mapper
from ..errors.provision_permission_set2_error import (
    ProvisionPermissionSet2ErrorBody,
    provision_permission_set2_error_mapper,
)
from ..errors.put_application_assignment_configuration_error import (
    PutApplicationAssignmentConfigurationErrorBody,
    put_application_assignment_configuration_error_mapper,
)
from ..errors.put_application_session_configuration_error import (
    PutApplicationSessionConfigurationErrorBody,
    put_application_session_configuration_error_mapper,
)
from ..errors.register_client_error import RegisterClientErrorBody, register_client_error_mapper
from ..errors.start_device_authorization_error import (
    StartDeviceAuthorizationErrorBody,
    start_device_authorization_error_mapper,
)
from ..models.client_register_request import ClientRegisterRequest, ClientRegisterRequestDict
from ..models.create_token_response import CreateTokenResponse
from ..models.create_token_with_iam_response import CreateTokenWithIamResponse
from ..models.device_authorization_request import DeviceAuthorizationRequest, DeviceAuthorizationRequestDict
from ..models.enums.x_amz_target_describe_application_provider import XAmzTargetDescribeApplicationProviderOrStr
from ..models.enums.x_amz_target_get_application_assignment_configuration import (
    XAmzTargetGetApplicationAssignmentConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_application_session_configuration import (
    XAmzTargetGetApplicationSessionConfigurationOrStr,
)
from ..models.enums.x_amz_target_is_member_in_groups import XAmzTargetIsMemberInGroupsOrStr
from ..models.enums.x_amz_target_list_account_assignments_for_principal import (
    XAmzTargetListAccountAssignmentsForPrincipalOrStr,
)
from ..models.enums.x_amz_target_list_application_providers import XAmzTargetListApplicationProvidersOrStr
from ..models.enums.x_amz_target_provision_permission_set import XAmzTargetProvisionPermissionSetOrStr
from ..models.enums.x_amz_target_put_application_assignment_configuration import (
    XAmzTargetPutApplicationAssignmentConfigurationOrStr,
)
from ..models.enums.x_amz_target_put_application_session_configuration import (
    XAmzTargetPutApplicationSessionConfigurationOrStr,
)
from ..models.get_role_credentials_response import GetRoleCredentialsResponse
from ..models.list_account_roles_response import ListAccountRolesResponse
from ..models.list_accounts_response import ListAccountsResponse
from ..models.register_client_response import RegisterClientResponse
from ..models.start_device_authorization_response import StartDeviceAuthorizationResponse
from ..models.token_aws_iam_t_request import TokenAwsIamTRequest, TokenAwsIamTRequestDict
from ..models.token_request import TokenRequest, TokenRequestDict
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def create_token(
        self,
        *,
        body: TokenRequest | TokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTokenResponse:
        """Creates and returns access and refresh tokens for clients that are authenticated using client secrets. The
        access token can be used to fetch short-lived credentials for the assigned AWS accounts or to access application
        APIs using bearer authentication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AuthorizationPendingException; ExpiredTokenException;
                InvalidGrantException; InvalidRequestException; InvalidScopeException; SlowDownException;
                UnauthorizedClientException; UnsupportedGrantTypeException InternalServerException
                InvalidClientException ``error`` is ``OidcAccessDeniedException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_token(body=body, request_options=request_options))

    def create_token_with_iam(
        self,
        *,
        body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> CreateTokenWithIamResponse:
        """Creates and returns access and refresh tokens for authorized client applications that are authenticated using
        any IAM entity, such as a service role or user. These tokens might contain defined scopes that specify
        permissions such as read:profile or write:data. Through downscoping, you can use the scopes parameter to request
        tokens with reduced permissions compared to the original client application's permissions or, if applicable, the
        refresh token's scopes. The access token can be used to fetch short-lived credentials for the assigned Amazon
        Web Services accounts or to access application APIs using bearer authentication. This API is used with Signature
        Version 4. For more information, see Amazon Web Services Signature Version 4 for API Requests.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AuthorizationPendingException; ExpiredTokenException;
                InvalidGrantException; InvalidRequestException; InvalidRequestRegionException; InvalidScopeException;
                SlowDownException; UnauthorizedClientException; UnsupportedGrantTypeException InternalServerException
                InvalidClientException ``error`` is ``OidcAccessDeniedException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.create_token_with_iam(body=body, request_options=request_options))

    def describe_application_provider(
        self,
        x_amz_target: XAmzTargetDescribeApplicationProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or
        customer managed application to IAM Identity Center.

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
            self._with_raw_response.describe_application_provider(x_amz_target, request_options=request_options)
        )

    def get_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration of PutApplicationAssignmentConfiguration.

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
            self._with_raw_response.get_application_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def get_application_session_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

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
            self._with_raw_response.get_application_session_configuration(x_amz_target, request_options=request_options)
        )

    def get_role_credentials(
        self,
        role_name: str,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetRoleCredentialsResponse:
        """Returns the STS short-term credentials for a given role name that is assigned to the user.

        Args:
            role_name: The friendly name of the role that is assigned to the user.
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.get_role_credentials(
                role_name, account_id, x_amz_sso_bearer_token, request_options=request_options
            ),
        )

    def is_member_in_groups2(
        self, x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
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
        return unwrap(self._with_raw_response.is_member_in_groups2(x_amz_target, request_options=request_options))

    def list_account_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has
        access to. This action must be called from the management account containing your organization instance of IAM
        Identity Center. This action is not valid for account instances of IAM Identity Center.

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
            self._with_raw_response.list_account_assignments_for_principal(
                x_amz_target, request_options=request_options
            ),
        )

    def list_account_roles(
        self,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountRolesResponse:
        """Lists all roles that are assigned to the user for a given AWS account.

        Args:
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: The page token from the previous response output when you request subsequent pages.
            max_result: The number of items that clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.list_account_roles(
                account_id,
                x_amz_sso_bearer_token,
                next_token=next_token,
                max_result=max_result,
                request_options=request_options,
            ),
        )

    def list_accounts(
        self,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListAccountsResponse:
        """Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the
        account. For more information, see Assign User Access in the IAM Identity Center User Guide. This operation
        returns a paginated response.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: (Optional) When requesting subsequent pages, this is the page token from the previous response
                output.
            max_result: This is the number of items clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            self._with_raw_response.list_accounts(
                x_amz_sso_bearer_token, next_token=next_token, max_result=max_result, request_options=request_options
            ),
        )

    def list_application_providers(
        self,
        x_amz_target: XAmzTargetListApplicationProvidersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the application providers configured in the IAM Identity Center identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_application_providers(x_amz_target, request_options=request_options))

    def logout(self, x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity
        Center service to invalidate the corresponding server-side IAM Identity Center sign in session. If a user uses
        IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an
        IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM
        Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary
        AWS credentials are returned to the client. After user logout, any existing IAM role sessions that were created
        by using IAM Identity Center permission sets continue based on the duration configured in the permission set.
        For more information, see User authentications in the IAM Identity Center User Guide.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException TooManyRequestsException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | TooManyRequestsException | RawError``."""
        return unwrap(self._with_raw_response.logout(x_amz_sso_bearer_token, request_options=request_options))

    def provision_permission_set2(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The process by which a specified permission set is provisioned to the specified target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.provision_permission_set2(x_amz_target, request_options=request_options))

    def put_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Configure how users gain access to an application. If AssignmentsRequired is true (default value), users
        don’t have access to the application unless an assignment is created using the CreateApplicationAssignment API.
        If false, all users have access to the application. If an assignment is created using
        CreateApplicationAssignment., the user retains access if AssignmentsRequired is set to true.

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
            self._with_raw_response.put_application_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def put_application_session_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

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
            self._with_raw_response.put_application_session_configuration(x_amz_target, request_options=request_options)
        )

    def register_client(
        self,
        *,
        body: ClientRegisterRequest | ClientRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> RegisterClientResponse:
        """Registers a public client with IAM Identity Center. This allows clients to perform authorization using the
        authorization code grant with Proof Key for Code Exchange (PKCE) or the device code grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidClientMetadataException; InvalidRedirectUriException;
                InvalidRequestException; InvalidScopeException; SlowDownException; UnsupportedGrantTypeException
                ``error`` is ``InvalidClientMetadataException | OidcInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.register_client(body=body, request_options=request_options))

    def start_device_authorization(
        self,
        *,
        body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> StartDeviceAuthorizationResponse:
        """Initiates device authorization by requesting a pair of verification codes from the authorization service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidClientException InvalidRequestException; SlowDownException;
                UnauthorizedClientException ``error`` is ``OidcInvalidRequestException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_device_authorization(body=body, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def create_token(
        self,
        *,
        body: TokenRequest | TokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTokenResponse:
        """Creates and returns access and refresh tokens for clients that are authenticated using client secrets. The
        access token can be used to fetch short-lived credentials for the assigned AWS accounts or to access application
        APIs using bearer authentication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AuthorizationPendingException; ExpiredTokenException;
                InvalidGrantException; InvalidRequestException; InvalidScopeException; SlowDownException;
                UnauthorizedClientException; UnsupportedGrantTypeException InternalServerException
                InvalidClientException ``error`` is ``OidcAccessDeniedException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_token(body=body, request_options=request_options))

    async def create_token_with_iam(
        self,
        *,
        body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> CreateTokenWithIamResponse:
        """Creates and returns access and refresh tokens for authorized client applications that are authenticated using
        any IAM entity, such as a service role or user. These tokens might contain defined scopes that specify
        permissions such as read:profile or write:data. Through downscoping, you can use the scopes parameter to request
        tokens with reduced permissions compared to the original client application's permissions or, if applicable, the
        refresh token's scopes. The access token can be used to fetch short-lived credentials for the assigned Amazon
        Web Services accounts or to access application APIs using bearer authentication. This API is used with Signature
        Version 4. For more information, see Amazon Web Services Signature Version 4 for API Requests.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException; AuthorizationPendingException; ExpiredTokenException;
                InvalidGrantException; InvalidRequestException; InvalidRequestRegionException; InvalidScopeException;
                SlowDownException; UnauthorizedClientException; UnsupportedGrantTypeException InternalServerException
                InvalidClientException ``error`` is ``OidcAccessDeniedException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.create_token_with_iam(body=body, request_options=request_options))

    async def describe_application_provider(
        self,
        x_amz_target: XAmzTargetDescribeApplicationProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or
        customer managed application to IAM Identity Center.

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
            await self._with_raw_response.describe_application_provider(x_amz_target, request_options=request_options)
        )

    async def get_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the configuration of PutApplicationAssignmentConfiguration.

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
            await self._with_raw_response.get_application_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_application_session_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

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
            await self._with_raw_response.get_application_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_role_credentials(
        self,
        role_name: str,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetRoleCredentialsResponse:
        """Returns the STS short-term credentials for a given role name that is assigned to the user.

        Args:
            role_name: The friendly name of the role that is assigned to the user.
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_role_credentials(
                role_name, account_id, x_amz_sso_bearer_token, request_options=request_options
            ),
        )

    async def is_member_in_groups2(
        self, x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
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
        return unwrap(await self._with_raw_response.is_member_in_groups2(x_amz_target, request_options=request_options))

    async def list_account_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has
        access to. This action must be called from the management account containing your organization instance of IAM
        Identity Center. This action is not valid for account instances of IAM Identity Center.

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
            await self._with_raw_response.list_account_assignments_for_principal(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_account_roles(
        self,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountRolesResponse:
        """Lists all roles that are assigned to the user for a given AWS account.

        Args:
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: The page token from the previous response output when you request subsequent pages.
            max_result: The number of items that clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_account_roles(
                account_id,
                x_amz_sso_bearer_token,
                next_token=next_token,
                max_result=max_result,
                request_options=request_options,
            ),
        )

    async def list_accounts(
        self,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListAccountsResponse:
        """Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the
        account. For more information, see Assign User Access in the IAM Identity Center User Guide. This operation
        returns a paginated response.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: (Optional) When requesting subsequent pages, this is the page token from the previous response
                output.
            max_result: This is the number of items clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException ResourceNotFoundException TooManyRequestsException UnauthorizedException
                ``error`` is ``InvalidRequestException | UnauthorizedException | ResourceNotFoundException |
                TooManyRequestsException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_accounts(
                x_amz_sso_bearer_token, next_token=next_token, max_result=max_result, request_options=request_options
            ),
        )

    async def list_application_providers(
        self,
        x_amz_target: XAmzTargetListApplicationProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the application providers configured in the IAM Identity Center identity store.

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
            await self._with_raw_response.list_application_providers(x_amz_target, request_options=request_options)
        )

    async def logout(
        self, x_amz_sso_bearer_token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity
        Center service to invalidate the corresponding server-side IAM Identity Center sign in session. If a user uses
        IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an
        IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM
        Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary
        AWS credentials are returned to the client. After user logout, any existing IAM role sessions that were created
        by using IAM Identity Center permission sets continue based on the duration configured in the permission set.
        For more information, see User authentications in the IAM Identity Center User Guide.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InvalidRequestException TooManyRequestsException UnauthorizedException ``error`` is
                ``InvalidRequestException | UnauthorizedException | TooManyRequestsException | RawError``."""
        return unwrap(await self._with_raw_response.logout(x_amz_sso_bearer_token, request_options=request_options))

    async def provision_permission_set2(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The process by which a specified permission set is provisioned to the specified target.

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
            await self._with_raw_response.provision_permission_set2(x_amz_target, request_options=request_options)
        )

    async def put_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Configure how users gain access to an application. If AssignmentsRequired is true (default value), users
        don’t have access to the application unless an assignment is created using the CreateApplicationAssignment API.
        If false, all users have access to the application. If an assignment is created using
        CreateApplicationAssignment., the user retains access if AssignmentsRequired is set to true.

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
            await self._with_raw_response.put_application_assignment_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_application_session_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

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
            await self._with_raw_response.put_application_session_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def register_client(
        self,
        *,
        body: ClientRegisterRequest | ClientRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> RegisterClientResponse:
        """Registers a public client with IAM Identity Center. This allows clients to perform authorization using the
        authorization code grant with Proof Key for Code Exchange (PKCE) or the device code grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidClientMetadataException; InvalidRedirectUriException;
                InvalidRequestException; InvalidScopeException; SlowDownException; UnsupportedGrantTypeException
                ``error`` is ``InvalidClientMetadataException | OidcInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.register_client(body=body, request_options=request_options))

    async def start_device_authorization(
        self,
        *,
        body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> StartDeviceAuthorizationResponse:
        """Initiates device authorization by requesting a pair of verification codes from the authorization service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidClientException InvalidRequestException; SlowDownException;
                UnauthorizedClientException ``error`` is ``OidcInvalidRequestException | InvalidClientException |
                OidcInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.start_device_authorization(body=body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_token(
        self,
        *,
        body: TokenRequest | TokenRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTokenResponse, CreateTokenErrorBody]:
        """Creates and returns access and refresh tokens for clients that are authenticated using client secrets. The
        access token can be used to fetch short-lived credentials for the assigned AWS accounts or to access application
        APIs using bearer authentication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TokenRequest | TokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTokenResponse],
            error_mapper=create_token_error_mapper,
            request_options=request_options,
        )

    def create_token_with_iam(
        self,
        *,
        body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTokenWithIamResponse, CreateTokenWithIamErrorBody]:
        """Creates and returns access and refresh tokens for authorized client applications that are authenticated using
        any IAM entity, such as a service role or user. These tokens might contain defined scopes that specify
        permissions such as read:profile or write:data. Through downscoping, you can use the scopes parameter to request
        tokens with reduced permissions compared to the original client application's permissions or, if applicable, the
        refresh token's scopes. The access token can be used to fetch short-lived credentials for the assigned Amazon
        Web Services accounts or to access application APIs using bearer authentication. This API is used with Signature
        Version 4. For more information, see Amazon Web Services Signature Version 4 for API Requests.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/token?aws_iam=t"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TokenAwsIamTRequest | TokenAwsIamTRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[CreateTokenWithIamResponse],
            error_mapper=create_token_with_iam_error_mapper,
            request_options=request_options,
        )

    def describe_application_provider(
        self,
        x_amz_target: XAmzTargetDescribeApplicationProviderOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationProviderErrorBody]:
        """Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or
        customer managed application to IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicationProvider"),
            headers=[
                param[XAmzTargetDescribeApplicationProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_application_provider_error_mapper,
            request_options=request_options,
        )

    def get_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAssignmentConfigurationErrorBody]:
        """Retrieves the configuration of PutApplicationAssignmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAssignmentConfiguration"),
            headers=[
                param[XAmzTargetGetApplicationAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    def get_application_session_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationSessionConfigurationErrorBody]:
        """Retrieves the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationSessionConfiguration"),
            headers=[
                param[XAmzTargetGetApplicationSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_application_session_configuration_error_mapper,
            request_options=request_options,
        )

    def get_role_credentials(
        self,
        role_name: str,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoleCredentialsResponse, GetRoleCredentialsErrorBody]:
        """Returns the STS short-term credentials for a given role name that is assigned to the user.

        Args:
            role_name: The friendly name of the role that is assigned to the user.
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/federation/credentials"),
            query_params=[param[str]("role_name", role_name), param[str]("account_id", account_id)],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetRoleCredentialsResponse],
            error_mapper=get_role_credentials_error_mapper,
            request_options=request_options,
        )

    def is_member_in_groups2(
        self, x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsMemberInGroups2ErrorBody]:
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
                param[XAmzTargetIsMemberInGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=is_member_in_groups2_error_mapper,
            request_options=request_options,
        )

    def list_account_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentsForPrincipalErrorBody]:
        """Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has
        access to. This action must be called from the management account containing your organization instance of IAM
        Identity Center. This action is not valid for account instances of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentsForPrincipal"),
            headers=[
                param[XAmzTargetListAccountAssignmentsForPrincipalOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_assignments_for_principal_error_mapper,
            request_options=request_options,
        )

    def list_account_roles(
        self,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountRolesResponse, ListAccountRolesErrorBody]:
        """Lists all roles that are assigned to the user for a given AWS account.

        Args:
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: The page token from the previous response output when you request subsequent pages.
            max_result: The number of items that clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/assignment/roles"),
            query_params=[
                param[str]("account_id", account_id),
                param[str | None]("next_token", next_token),
                param[int | None]("max_result", max_result),
            ],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountRolesResponse],
            error_mapper=list_account_roles_error_mapper,
            request_options=request_options,
        )

    def list_accounts(
        self,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountsResponse, ListAccountsErrorBody]:
        """Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the
        account. For more information, see Assign User Access in the IAM Identity Center User Guide. This operation
        returns a paginated response.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: (Optional) When requesting subsequent pages, this is the page token from the previous response
                output.
            max_result: This is the number of items clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/assignment/accounts"),
            query_params=[param[str | None]("next_token", next_token), param[int | None]("max_result", max_result)],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListAccountsResponse],
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )

    def list_application_providers(
        self,
        x_amz_target: XAmzTargetListApplicationProvidersOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationProvidersErrorBody]:
        """Lists the application providers configured in the IAM Identity Center identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationProviders"),
            headers=[
                param[XAmzTargetListApplicationProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_application_providers_error_mapper,
            request_options=request_options,
        )

    def logout(
        self, x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, LogoutErrorBody]:
        """Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity
        Center service to invalidate the corresponding server-side IAM Identity Center sign in session. If a user uses
        IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an
        IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM
        Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary
        AWS credentials are returned to the client. After user logout, any existing IAM role sessions that were created
        by using IAM Identity Center permission sets continue based on the duration configured in the permission set.
        For more information, see User authentications in the IAM Identity Center User Guide.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/logout"),
            headers=[
                param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[str],
            error_mapper=logout_error_mapper,
            request_options=request_options,
        )

    def provision_permission_set2(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvisionPermissionSet2ErrorBody]:
        """The process by which a specified permission set is provisioned to the specified target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ProvisionPermissionSet"),
            headers=[
                param[XAmzTargetProvisionPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=provision_permission_set2_error_mapper,
            request_options=request_options,
        )

    def put_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationAssignmentConfigurationErrorBody]:
        """Configure how users gain access to an application. If AssignmentsRequired is true (default value), users
        don’t have access to the application unless an assignment is created using the CreateApplicationAssignment API.
        If false, all users have access to the application. If an assignment is created using
        CreateApplicationAssignment., the user retains access if AssignmentsRequired is set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAssignmentConfiguration"),
            headers=[
                param[XAmzTargetPutApplicationAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_application_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    def put_application_session_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationSessionConfigurationErrorBody]:
        """Updates the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationSessionConfiguration"),
            headers=[
                param[XAmzTargetPutApplicationSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_application_session_configuration_error_mapper,
            request_options=request_options,
        )

    def register_client(
        self,
        *,
        body: ClientRegisterRequest | ClientRegisterRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterClientResponse, RegisterClientErrorBody]:
        """Registers a public client with IAM Identity Center. This allows clients to perform authorization using the
        authorization code grant with Proof Key for Code Exchange (PKCE) or the device code grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/client/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClientRegisterRequest | ClientRegisterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[RegisterClientResponse],
            error_mapper=register_client_error_mapper,
            request_options=request_options,
        )

    def start_device_authorization(
        self,
        *,
        body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDeviceAuthorizationResponse, StartDeviceAuthorizationErrorBody]:
        """Initiates device authorization by requesting a pair of verification codes from the authorization service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/device_authorization"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[StartDeviceAuthorizationResponse],
            error_mapper=start_device_authorization_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_token(
        self,
        *,
        body: TokenRequest | TokenRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTokenResponse, CreateTokenErrorBody]:
        """Creates and returns access and refresh tokens for clients that are authenticated using client secrets. The
        access token can be used to fetch short-lived credentials for the assigned AWS accounts or to access application
        APIs using bearer authentication.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TokenRequest | TokenRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTokenResponse],
            error_mapper=create_token_error_mapper,
            request_options=request_options,
        )

    async def create_token_with_iam(
        self,
        *,
        body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[CreateTokenWithIamResponse, CreateTokenWithIamErrorBody]:
        """Creates and returns access and refresh tokens for authorized client applications that are authenticated using
        any IAM entity, such as a service role or user. These tokens might contain defined scopes that specify
        permissions such as read:profile or write:data. Through downscoping, you can use the scopes parameter to request
        tokens with reduced permissions compared to the original client application's permissions or, if applicable, the
        refresh token's scopes. The access token can be used to fetch short-lived credentials for the assigned Amazon
        Web Services accounts or to access application APIs using bearer authentication. This API is used with Signature
        Version 4. For more information, see Amazon Web Services Signature Version 4 for API Requests.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/token?aws_iam=t"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[TokenAwsIamTRequest | TokenAwsIamTRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[CreateTokenWithIamResponse],
            error_mapper=create_token_with_iam_error_mapper,
            request_options=request_options,
        )

    async def describe_application_provider(
        self,
        x_amz_target: XAmzTargetDescribeApplicationProviderOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeApplicationProviderErrorBody]:
        """Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or
        customer managed application to IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeApplicationProvider"),
            headers=[
                param[XAmzTargetDescribeApplicationProviderOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_application_provider_error_mapper,
            request_options=request_options,
        )

    async def get_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationAssignmentConfigurationErrorBody]:
        """Retrieves the configuration of PutApplicationAssignmentConfiguration.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationAssignmentConfiguration"),
            headers=[
                param[XAmzTargetGetApplicationAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_application_session_configuration(
        self,
        x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetApplicationSessionConfigurationErrorBody]:
        """Retrieves the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetApplicationSessionConfiguration"),
            headers=[
                param[XAmzTargetGetApplicationSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_application_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_role_credentials(
        self,
        role_name: str,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetRoleCredentialsResponse, GetRoleCredentialsErrorBody]:
        """Returns the STS short-term credentials for a given role name that is assigned to the user.

        Args:
            role_name: The friendly name of the role that is assigned to the user.
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/federation/credentials"),
            query_params=[param[str]("role_name", role_name), param[str]("account_id", account_id)],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetRoleCredentialsResponse],
            error_mapper=get_role_credentials_error_mapper,
            request_options=request_options,
        )

    async def is_member_in_groups2(
        self, x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, IsMemberInGroups2ErrorBody]:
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
                param[XAmzTargetIsMemberInGroupsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=is_member_in_groups2_error_mapper,
            request_options=request_options,
        )

    async def list_account_assignments_for_principal(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentsForPrincipalErrorBody]:
        """Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has
        access to. This action must be called from the management account containing your organization instance of IAM
        Identity Center. This action is not valid for account instances of IAM Identity Center.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentsForPrincipal"),
            headers=[
                param[XAmzTargetListAccountAssignmentsForPrincipalOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_assignments_for_principal_error_mapper,
            request_options=request_options,
        )

    async def list_account_roles(
        self,
        account_id: str,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountRolesResponse, ListAccountRolesErrorBody]:
        """Lists all roles that are assigned to the user for a given AWS account.

        Args:
            account_id: The identifier for the AWS account that is assigned to the user.
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: The page token from the previous response output when you request subsequent pages.
            max_result: The number of items that clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/assignment/roles"),
            query_params=[
                param[str]("account_id", account_id),
                param[str | None]("next_token", next_token),
                param[int | None]("max_result", max_result),
            ],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountRolesResponse],
            error_mapper=list_account_roles_error_mapper,
            request_options=request_options,
        )

    async def list_accounts(
        self,
        x_amz_sso_bearer_token: str,
        *,
        next_token: str | None = None,
        max_result: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListAccountsResponse, ListAccountsErrorBody]:
        """Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the
        account. For more information, see Assign User Access in the IAM Identity Center User Guide. This operation
        returns a paginated response.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            next_token: (Optional) When requesting subsequent pages, this is the page token from the previous response
                output.
            max_result: This is the number of items clients can request per page.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.tertiary("/assignment/accounts"),
            query_params=[param[str | None]("next_token", next_token), param[int | None]("max_result", max_result)],
            headers=[param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListAccountsResponse],
            error_mapper=list_accounts_error_mapper,
            request_options=request_options,
        )

    async def list_application_providers(
        self,
        x_amz_target: XAmzTargetListApplicationProvidersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListApplicationProvidersErrorBody]:
        """Lists the application providers configured in the IAM Identity Center identity store.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListApplicationProviders"),
            headers=[
                param[XAmzTargetListApplicationProvidersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_application_providers_error_mapper,
            request_options=request_options,
        )

    async def logout(
        self, x_amz_sso_bearer_token: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, LogoutErrorBody]:
        """Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity
        Center service to invalidate the corresponding server-side IAM Identity Center sign in session. If a user uses
        IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an
        IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM
        Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary
        AWS credentials are returned to the client. After user logout, any existing IAM role sessions that were created
        by using IAM Identity Center permission sets continue based on the duration configured in the permission set.
        For more information, see User authentications in the IAM Identity Center User Guide.

        Args:
            x_amz_sso_bearer_token: The token issued by the CreateToken API call. For more information, see CreateToken
                in the IAM Identity Center OIDC API Reference Guide.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.tertiary("/logout"),
            headers=[
                param[str]("x-amz-sso_bearer_token", x_amz_sso_bearer_token),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[str],
            error_mapper=logout_error_mapper,
            request_options=request_options,
        )

    async def provision_permission_set2(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvisionPermissionSet2ErrorBody]:
        """The process by which a specified permission set is provisioned to the specified target.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ProvisionPermissionSet"),
            headers=[
                param[XAmzTargetProvisionPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=provision_permission_set2_error_mapper,
            request_options=request_options,
        )

    async def put_application_assignment_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationAssignmentConfigurationErrorBody]:
        """Configure how users gain access to an application. If AssignmentsRequired is true (default value), users
        don’t have access to the application unless an assignment is created using the CreateApplicationAssignment API.
        If false, all users have access to the application. If an assignment is created using
        CreateApplicationAssignment., the user retains access if AssignmentsRequired is set to true.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationAssignmentConfiguration"),
            headers=[
                param[XAmzTargetPutApplicationAssignmentConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_application_assignment_configuration_error_mapper,
            request_options=request_options,
        )

    async def put_application_session_configuration(
        self,
        x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutApplicationSessionConfigurationErrorBody]:
        """Updates the session configuration for an application in IAM Identity Center. The session configuration
        determines how users can access an application. This includes whether user background sessions are enabled. User
        background sessions allow users to start a job on a supported Amazon Web Services managed application without
        having to remain signed in to an active session while the job runs.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutApplicationSessionConfiguration"),
            headers=[
                param[XAmzTargetPutApplicationSessionConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_application_session_configuration_error_mapper,
            request_options=request_options,
        )

    async def register_client(
        self,
        *,
        body: ClientRegisterRequest | ClientRegisterRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[RegisterClientResponse, RegisterClientErrorBody]:
        """Registers a public client with IAM Identity Center. This allows clients to perform authorization using the
        authorization code grant with Proof Key for Code Exchange (PKCE) or the device code grant.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/client/register"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[ClientRegisterRequest | ClientRegisterRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[RegisterClientResponse],
            error_mapper=register_client_error_mapper,
            request_options=request_options,
        )

    async def start_device_authorization(
        self,
        *,
        body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[StartDeviceAuthorizationResponse, StartDeviceAuthorizationErrorBody]:
        """Initiates device authorization by requesting a pair of verification codes from the authorization service.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.quaternary("/device_authorization"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[StartDeviceAuthorizationResponse],
            error_mapper=start_device_authorization_error_mapper,
            request_options=request_options,
        )
