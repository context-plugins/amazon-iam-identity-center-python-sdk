<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_iam_identity_center/apis/operations.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.create_token

- **Route**: `POST /token`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def create_token(*, body: TokenRequest | TokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTokenResponse`
- **Returns (raw)**: `ApiResult[CreateTokenResponse, CreateTokenErrorBody]`
- **Error**: `CreateTokenErrorBody` — **Case A (typed)**
- **Error arms**: `OidcAccessDeniedException` [400] · `InvalidClientException` [401] · `OidcInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TokenRequest` | `amazon_iam_identity_center/models/token_request.py` |
| `TokenRequestDict` | `amazon_iam_identity_center/models/token_request.py` |
| `CreateTokenResponse` | `amazon_iam_identity_center/models/create_token_response.py` |
| `CreateTokenErrorBody` | `amazon_iam_identity_center/errors/create_token_error.py` |
| `OidcAccessDeniedException` | `amazon_iam_identity_center/models/oidc_access_denied_exception.py` |
| `InvalidClientException` | `amazon_iam_identity_center/models/invalid_client_exception.py` |
| `OidcInternalServerException` | `amazon_iam_identity_center/models/oidc_internal_server_exception.py` |

### client.operations.create_token_with_iam

- **Route**: `POST /token?aws_iam=t`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def create_token_with_iam(*, body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateTokenWithIamResponse`
- **Returns (raw)**: `ApiResult[CreateTokenWithIamResponse, CreateTokenWithIamErrorBody]`
- **Error**: `CreateTokenWithIamErrorBody` — **Case A (typed)**
- **Error arms**: `OidcAccessDeniedException` [400] · `InvalidClientException` [401] · `OidcInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TokenAwsIamTRequest` | `amazon_iam_identity_center/models/token_aws_iam_t_request.py` |
| `TokenAwsIamTRequestDict` | `amazon_iam_identity_center/models/token_aws_iam_t_request.py` |
| `CreateTokenWithIamResponse` | `amazon_iam_identity_center/models/create_token_with_iam_response.py` |
| `CreateTokenWithIamErrorBody` | `amazon_iam_identity_center/errors/create_token_with_iam_error.py` |
| `OidcAccessDeniedException` | `amazon_iam_identity_center/models/oidc_access_denied_exception.py` |
| `InvalidClientException` | `amazon_iam_identity_center/models/invalid_client_exception.py` |
| `OidcInternalServerException` | `amazon_iam_identity_center/models/oidc_internal_server_exception.py` |

### client.operations.describe_application_provider

- **Route**: `POST /#DescribeApplicationProvider`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application_provider(x_amz_target: XAmzTargetDescribeApplicationProviderOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApplicationProviderErrorBody]`
- **Error**: `DescribeApplicationProviderErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApplicationProviderOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_application_provider.py` |
| `DescribeApplicationProviderErrorBody` | `amazon_iam_identity_center/errors/describe_application_provider_error.py` |

### client.operations.get_application_assignment_configuration

- **Route**: `POST /#GetApplicationAssignmentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application_assignment_configuration(x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationAssignmentConfigurationErrorBody]`
- **Error**: `GetApplicationAssignmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationAssignmentConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_application_assignment_configuration.py` |
| `GetApplicationAssignmentConfigurationErrorBody` | `amazon_iam_identity_center/errors/get_application_assignment_configuration_error.py` |

### client.operations.get_application_session_configuration

- **Route**: `POST /#GetApplicationSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application_session_configuration(x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationSessionConfigurationErrorBody]`
- **Error**: `GetApplicationSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationSessionConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_application_session_configuration.py` |
| `GetApplicationSessionConfigurationErrorBody` | `amazon_iam_identity_center/errors/get_application_session_configuration_error.py` |

### client.operations.get_role_credentials

- **Route**: `GET /federation/credentials`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def get_role_credentials(role_name: str, account_id: str, x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `role_name`, `account_id`, `x_amz_sso_bearer_token`
- **Params**: `role_name` — query · `account_id` — query · `x_amz_sso_bearer_token` — header `x-amz-sso_bearer_token`
- **Returns (parsed)**: `GetRoleCredentialsResponse`
- **Returns (raw)**: `ApiResult[GetRoleCredentialsResponse, GetRoleCredentialsErrorBody]`
- **Error**: `GetRoleCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetRoleCredentialsResponse` | `amazon_iam_identity_center/models/get_role_credentials_response.py` |
| `GetRoleCredentialsErrorBody` | `amazon_iam_identity_center/errors/get_role_credentials_error.py` |
| `InvalidRequestException` | `amazon_iam_identity_center/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iam_identity_center/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_identity_center/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_iam_identity_center/models/too_many_requests_exception.py` |

### client.operations.is_member_in_groups2

- **Route**: `POST /#IsMemberInGroups`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def is_member_in_groups2(x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IsMemberInGroups2ErrorBody]`
- **Error**: `IsMemberInGroups2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetIsMemberInGroupsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_is_member_in_groups.py` |
| `IsMemberInGroups2ErrorBody` | `amazon_iam_identity_center/errors/is_member_in_groups2_error.py` |

### client.operations.list_account_assignments_for_principal

- **Route**: `POST /#ListAccountAssignmentsForPrincipal`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_assignments_for_principal(x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountAssignmentsForPrincipalErrorBody]`
- **Error**: `ListAccountAssignmentsForPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountAssignmentsForPrincipalOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignments_for_principal.py` |
| `ListAccountAssignmentsForPrincipalErrorBody` | `amazon_iam_identity_center/errors/list_account_assignments_for_principal_error.py` |

### client.operations.list_account_roles

- **Route**: `GET /assignment/roles`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_account_roles(account_id: str, x_amz_sso_bearer_token: str, *, next_token: str | None = None, max_result: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `account_id`, `x_amz_sso_bearer_token`
- **Params**: `account_id` — query · `next_token` — query · `max_result` — query · `x_amz_sso_bearer_token` — header `x-amz-sso_bearer_token`
- **Returns (parsed)**: `ListAccountRolesResponse`
- **Returns (raw)**: `ApiResult[ListAccountRolesResponse, ListAccountRolesErrorBody]`
- **Error**: `ListAccountRolesErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAccountRolesResponse` | `amazon_iam_identity_center/models/list_account_roles_response.py` |
| `ListAccountRolesErrorBody` | `amazon_iam_identity_center/errors/list_account_roles_error.py` |
| `InvalidRequestException` | `amazon_iam_identity_center/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iam_identity_center/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_identity_center/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_iam_identity_center/models/too_many_requests_exception.py` |

### client.operations.list_accounts

- **Route**: `GET /assignment/accounts`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def list_accounts(x_amz_sso_bearer_token: str, *, next_token: str | None = None, max_result: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_sso_bearer_token`
- **Params**: `next_token` — query · `max_result` — query · `x_amz_sso_bearer_token` — header `x-amz-sso_bearer_token`
- **Returns (parsed)**: `ListAccountsResponse`
- **Returns (raw)**: `ApiResult[ListAccountsResponse, ListAccountsErrorBody]`
- **Error**: `ListAccountsErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `ResourceNotFoundException` [404] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListAccountsResponse` | `amazon_iam_identity_center/models/list_accounts_response.py` |
| `ListAccountsErrorBody` | `amazon_iam_identity_center/errors/list_accounts_error.py` |
| `InvalidRequestException` | `amazon_iam_identity_center/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iam_identity_center/models/unauthorized_exception.py` |
| `ResourceNotFoundException` | `amazon_iam_identity_center/models/resource_not_found_exception.py` |
| `TooManyRequestsException` | `amazon_iam_identity_center/models/too_many_requests_exception.py` |

### client.operations.list_application_providers

- **Route**: `POST /#ListApplicationProviders`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_providers(x_amz_target: XAmzTargetListApplicationProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationProvidersErrorBody]`
- **Error**: `ListApplicationProvidersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationProvidersOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_providers.py` |
| `ListApplicationProvidersErrorBody` | `amazon_iam_identity_center/errors/list_application_providers_error.py` |

### client.operations.logout

- **Route**: `POST /logout`
- **Auth**: `sigv4`
- **Server**: `tertiary`
- **Signature**: `def logout(x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_sso_bearer_token`
- **Params**: `x_amz_sso_bearer_token` — header `x-amz-sso_bearer_token`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, LogoutErrorBody]`
- **Error**: `LogoutErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidRequestException` [400] · `UnauthorizedException` [401] · `TooManyRequestsException` [429] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `LogoutErrorBody` | `amazon_iam_identity_center/errors/logout_error.py` |
| `InvalidRequestException` | `amazon_iam_identity_center/models/invalid_request_exception.py` |
| `UnauthorizedException` | `amazon_iam_identity_center/models/unauthorized_exception.py` |
| `TooManyRequestsException` | `amazon_iam_identity_center/models/too_many_requests_exception.py` |

### client.operations.provision_permission_set2

- **Route**: `POST /#ProvisionPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_permission_set2(x_amz_target: XAmzTargetProvisionPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ProvisionPermissionSet2ErrorBody]`
- **Error**: `ProvisionPermissionSet2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetProvisionPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_provision_permission_set.py` |
| `ProvisionPermissionSet2ErrorBody` | `amazon_iam_identity_center/errors/provision_permission_set2_error.py` |

### client.operations.put_application_assignment_configuration

- **Route**: `POST /#PutApplicationAssignmentConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_application_assignment_configuration(x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApplicationAssignmentConfigurationErrorBody]`
- **Error**: `PutApplicationAssignmentConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutApplicationAssignmentConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_put_application_assignment_configuration.py` |
| `PutApplicationAssignmentConfigurationErrorBody` | `amazon_iam_identity_center/errors/put_application_assignment_configuration_error.py` |

### client.operations.put_application_session_configuration

- **Route**: `POST /#PutApplicationSessionConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_application_session_configuration(x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApplicationSessionConfigurationErrorBody]`
- **Error**: `PutApplicationSessionConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutApplicationSessionConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_put_application_session_configuration.py` |
| `PutApplicationSessionConfigurationErrorBody` | `amazon_iam_identity_center/errors/put_application_session_configuration_error.py` |

### client.operations.register_client

- **Route**: `POST /client/register`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def register_client(*, body: ClientRegisterRequest | ClientRegisterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `RegisterClientResponse`
- **Returns (raw)**: `ApiResult[RegisterClientResponse, RegisterClientErrorBody]`
- **Error**: `RegisterClientErrorBody` — **Case A (typed)**
- **Error arms**: `InvalidClientMetadataException` [400] · `OidcInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ClientRegisterRequest` | `amazon_iam_identity_center/models/client_register_request.py` |
| `ClientRegisterRequestDict` | `amazon_iam_identity_center/models/client_register_request.py` |
| `RegisterClientResponse` | `amazon_iam_identity_center/models/register_client_response.py` |
| `RegisterClientErrorBody` | `amazon_iam_identity_center/errors/register_client_error.py` |
| `InvalidClientMetadataException` | `amazon_iam_identity_center/models/invalid_client_metadata_exception.py` |
| `OidcInternalServerException` | `amazon_iam_identity_center/models/oidc_internal_server_exception.py` |

### client.operations.start_device_authorization

- **Route**: `POST /device_authorization`
- **Auth**: `sigv4`
- **Server**: `quaternary`
- **Signature**: `def start_device_authorization(*, body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `StartDeviceAuthorizationResponse`
- **Returns (raw)**: `ApiResult[StartDeviceAuthorizationResponse, StartDeviceAuthorizationErrorBody]`
- **Error**: `StartDeviceAuthorizationErrorBody` — **Case A (typed)**
- **Error arms**: `OidcInvalidRequestException` [400] · `InvalidClientException` [401] · `OidcInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeviceAuthorizationRequest` | `amazon_iam_identity_center/models/device_authorization_request.py` |
| `DeviceAuthorizationRequestDict` | `amazon_iam_identity_center/models/device_authorization_request.py` |
| `StartDeviceAuthorizationResponse` | `amazon_iam_identity_center/models/start_device_authorization_response.py` |
| `StartDeviceAuthorizationErrorBody` | `amazon_iam_identity_center/errors/start_device_authorization_error.py` |
| `OidcInvalidRequestException` | `amazon_iam_identity_center/models/oidc_invalid_request_exception.py` |
| `InvalidClientException` | `amazon_iam_identity_center/models/invalid_client_exception.py` |
| `OidcInternalServerException` | `amazon_iam_identity_center/models/oidc_internal_server_exception.py` |

