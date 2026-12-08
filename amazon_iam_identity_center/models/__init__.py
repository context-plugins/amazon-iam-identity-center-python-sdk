from . import enums
from .access_control_attribute import AccessControlAttribute, AccessControlAttributeDict
from .access_control_attribute_value import AccessControlAttributeValue, AccessControlAttributeValueDict
from .access_denied_exception import AccessDeniedException, AccessDeniedExceptionDict
from .access_denied_exception_error import AccessDeniedExceptionError, AccessDeniedExceptionErrorDict
from .account_assignment import AccountAssignment, AccountAssignmentDict
from .account_assignment_for_principal import AccountAssignmentForPrincipal, AccountAssignmentForPrincipalDict
from .account_assignment_operation_status import AccountAssignmentOperationStatus, AccountAssignmentOperationStatusDict
from .account_assignment_operation_status_metadata import (
    AccountAssignmentOperationStatusMetadata,
    AccountAssignmentOperationStatusMetadataDict,
)
from .account_info import AccountInfo, AccountInfoDict
from .add_region_request import AddRegionRequest, AddRegionRequestDict
from .add_region_response import AddRegionResponse, AddRegionResponseDict
from .address import Address, AddressDict
from .alternate_identifier import AlternateIdentifier, AlternateIdentifierDict
from .application import Application, ApplicationDict
from .application_assignment import ApplicationAssignment, ApplicationAssignmentDict
from .application_assignment_for_principal import (
    ApplicationAssignmentForPrincipal,
    ApplicationAssignmentForPrincipalDict,
)
from .application_provider import ApplicationProvider, ApplicationProviderDict
from .attach_customer_managed_policy_reference_to_permission_set_request import (
    AttachCustomerManagedPolicyReferenceToPermissionSetRequest,
    AttachCustomerManagedPolicyReferenceToPermissionSetRequestDict,
)
from .attach_managed_policy_to_permission_set_request import (
    AttachManagedPolicyToPermissionSetRequest,
    AttachManagedPolicyToPermissionSetRequestDict,
)
from .attached_managed_policy import AttachedManagedPolicy, AttachedManagedPolicyDict
from .attribute_operation import AttributeOperation, AttributeOperationDict
from .authentication_method import AuthenticationMethod, AuthenticationMethodDict
from .authentication_method_item import AuthenticationMethodItem, AuthenticationMethodItemDict
from .authorization_code_grant import AuthorizationCodeGrant, AuthorizationCodeGrantDict
from .authorized_token_issuer import AuthorizedTokenIssuer, AuthorizedTokenIssuerDict
from .aws_additional_details import AwsAdditionalDetails, AwsAdditionalDetailsDict
from .client_register_request import ClientRegisterRequest, ClientRegisterRequestDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .create_account_assignment_request import CreateAccountAssignmentRequest, CreateAccountAssignmentRequestDict
from .create_account_assignment_response import CreateAccountAssignmentResponse, CreateAccountAssignmentResponseDict
from .create_application_assignment_request import (
    CreateApplicationAssignmentRequest,
    CreateApplicationAssignmentRequestDict,
)
from .create_application_request import CreateApplicationRequest, CreateApplicationRequestDict
from .create_application_response import CreateApplicationResponse, CreateApplicationResponseDict
from .create_group_membership_request import CreateGroupMembershipRequest, CreateGroupMembershipRequestDict
from .create_group_membership_response import CreateGroupMembershipResponse, CreateGroupMembershipResponseDict
from .create_group_request import CreateGroupRequest, CreateGroupRequestDict
from .create_group_response import CreateGroupResponse, CreateGroupResponseDict
from .create_instance_access_control_attribute_configuration_request import (
    CreateInstanceAccessControlAttributeConfigurationRequest,
    CreateInstanceAccessControlAttributeConfigurationRequestDict,
)
from .create_instance_request import CreateInstanceRequest, CreateInstanceRequestDict
from .create_instance_response import CreateInstanceResponse, CreateInstanceResponseDict
from .create_permission_set_request import CreatePermissionSetRequest, CreatePermissionSetRequestDict
from .create_permission_set_response import CreatePermissionSetResponse, CreatePermissionSetResponseDict
from .create_token_response import CreateTokenResponse, CreateTokenResponseDict
from .create_token_with_iam_response import CreateTokenWithIamResponse, CreateTokenWithIamResponseDict
from .create_trusted_token_issuer_request import CreateTrustedTokenIssuerRequest, CreateTrustedTokenIssuerRequestDict
from .create_trusted_token_issuer_response import CreateTrustedTokenIssuerResponse, CreateTrustedTokenIssuerResponseDict
from .create_user_request import CreateUserRequest, CreateUserRequestDict
from .create_user_response import CreateUserResponse, CreateUserResponseDict
from .customer_managed_policy_reference import CustomerManagedPolicyReference, CustomerManagedPolicyReferenceDict
from .delete_account_assignment_request import DeleteAccountAssignmentRequest, DeleteAccountAssignmentRequestDict
from .delete_account_assignment_response import DeleteAccountAssignmentResponse, DeleteAccountAssignmentResponseDict
from .delete_application_access_scope_request import (
    DeleteApplicationAccessScopeRequest,
    DeleteApplicationAccessScopeRequestDict,
)
from .delete_application_assignment_request import (
    DeleteApplicationAssignmentRequest,
    DeleteApplicationAssignmentRequestDict,
)
from .delete_application_authentication_method_request import (
    DeleteApplicationAuthenticationMethodRequest,
    DeleteApplicationAuthenticationMethodRequestDict,
)
from .delete_application_grant_request import DeleteApplicationGrantRequest, DeleteApplicationGrantRequestDict
from .delete_application_request import DeleteApplicationRequest, DeleteApplicationRequestDict
from .delete_group_membership_request import DeleteGroupMembershipRequest, DeleteGroupMembershipRequestDict
from .delete_group_request import DeleteGroupRequest, DeleteGroupRequestDict
from .delete_inline_policy_from_permission_set_request import (
    DeleteInlinePolicyFromPermissionSetRequest,
    DeleteInlinePolicyFromPermissionSetRequestDict,
)
from .delete_instance_access_control_attribute_configuration_request import (
    DeleteInstanceAccessControlAttributeConfigurationRequest,
    DeleteInstanceAccessControlAttributeConfigurationRequestDict,
)
from .delete_instance_request import DeleteInstanceRequest, DeleteInstanceRequestDict
from .delete_permission_set_request import DeletePermissionSetRequest, DeletePermissionSetRequestDict
from .delete_permissions_boundary_from_permission_set_request import (
    DeletePermissionsBoundaryFromPermissionSetRequest,
    DeletePermissionsBoundaryFromPermissionSetRequestDict,
)
from .delete_trusted_token_issuer_request import DeleteTrustedTokenIssuerRequest, DeleteTrustedTokenIssuerRequestDict
from .delete_user_request import DeleteUserRequest, DeleteUserRequestDict
from .describe_account_assignment_creation_status_request import (
    DescribeAccountAssignmentCreationStatusRequest,
    DescribeAccountAssignmentCreationStatusRequestDict,
)
from .describe_account_assignment_creation_status_response import (
    DescribeAccountAssignmentCreationStatusResponse,
    DescribeAccountAssignmentCreationStatusResponseDict,
)
from .describe_account_assignment_deletion_status_request import (
    DescribeAccountAssignmentDeletionStatusRequest,
    DescribeAccountAssignmentDeletionStatusRequestDict,
)
from .describe_account_assignment_deletion_status_response import (
    DescribeAccountAssignmentDeletionStatusResponse,
    DescribeAccountAssignmentDeletionStatusResponseDict,
)
from .describe_application_assignment_request import (
    DescribeApplicationAssignmentRequest,
    DescribeApplicationAssignmentRequestDict,
)
from .describe_application_assignment_response import (
    DescribeApplicationAssignmentResponse,
    DescribeApplicationAssignmentResponseDict,
)
from .describe_application_provider_request import (
    DescribeApplicationProviderRequest,
    DescribeApplicationProviderRequestDict,
)
from .describe_application_provider_response import (
    DescribeApplicationProviderResponse,
    DescribeApplicationProviderResponseDict,
)
from .describe_application_request import DescribeApplicationRequest, DescribeApplicationRequestDict
from .describe_application_response import DescribeApplicationResponse, DescribeApplicationResponseDict
from .describe_group_membership_request import DescribeGroupMembershipRequest, DescribeGroupMembershipRequestDict
from .describe_group_membership_response import DescribeGroupMembershipResponse, DescribeGroupMembershipResponseDict
from .describe_group_request import DescribeGroupRequest, DescribeGroupRequestDict
from .describe_group_response import DescribeGroupResponse, DescribeGroupResponseDict
from .describe_identity_store_request import DescribeIdentityStoreRequest, DescribeIdentityStoreRequestDict
from .describe_identity_store_response import DescribeIdentityStoreResponse, DescribeIdentityStoreResponseDict
from .describe_instance_access_control_attribute_configuration_request import (
    DescribeInstanceAccessControlAttributeConfigurationRequest,
    DescribeInstanceAccessControlAttributeConfigurationRequestDict,
)
from .describe_instance_access_control_attribute_configuration_response import (
    DescribeInstanceAccessControlAttributeConfigurationResponse,
    DescribeInstanceAccessControlAttributeConfigurationResponseDict,
)
from .describe_instance_request import DescribeInstanceRequest, DescribeInstanceRequestDict
from .describe_instance_response import DescribeInstanceResponse, DescribeInstanceResponseDict
from .describe_permission_set_provisioning_status_request import (
    DescribePermissionSetProvisioningStatusRequest,
    DescribePermissionSetProvisioningStatusRequestDict,
)
from .describe_permission_set_provisioning_status_response import (
    DescribePermissionSetProvisioningStatusResponse,
    DescribePermissionSetProvisioningStatusResponseDict,
)
from .describe_permission_set_request import DescribePermissionSetRequest, DescribePermissionSetRequestDict
from .describe_permission_set_response import DescribePermissionSetResponse, DescribePermissionSetResponseDict
from .describe_region_request import DescribeRegionRequest, DescribeRegionRequestDict
from .describe_region_response import DescribeRegionResponse, DescribeRegionResponseDict
from .describe_trusted_token_issuer_request import (
    DescribeTrustedTokenIssuerRequest,
    DescribeTrustedTokenIssuerRequestDict,
)
from .describe_trusted_token_issuer_response import (
    DescribeTrustedTokenIssuerResponse,
    DescribeTrustedTokenIssuerResponseDict,
)
from .describe_user_request import DescribeUserRequest, DescribeUserRequestDict
from .describe_user_response import DescribeUserResponse, DescribeUserResponseDict
from .detach_customer_managed_policy_reference_from_permission_set_request import (
    DetachCustomerManagedPolicyReferenceFromPermissionSetRequest,
    DetachCustomerManagedPolicyReferenceFromPermissionSetRequestDict,
)
from .detach_managed_policy_from_permission_set_request import (
    DetachManagedPolicyFromPermissionSetRequest,
    DetachManagedPolicyFromPermissionSetRequestDict,
)
from .device_authorization_request import DeviceAuthorizationRequest, DeviceAuthorizationRequestDict
from .display_data import DisplayData, DisplayDataDict
from .email import Email, EmailDict
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .encryption_configuration_details import EncryptionConfigurationDetails, EncryptionConfigurationDetailsDict
from .external_id import ExternalId, ExternalIdDict
from .filter import Filter, FilterDict
from .get_application_access_scope_request import GetApplicationAccessScopeRequest, GetApplicationAccessScopeRequestDict
from .get_application_access_scope_response import (
    GetApplicationAccessScopeResponse,
    GetApplicationAccessScopeResponseDict,
)
from .get_application_assignment_configuration_request import (
    GetApplicationAssignmentConfigurationRequest,
    GetApplicationAssignmentConfigurationRequestDict,
)
from .get_application_assignment_configuration_response import (
    GetApplicationAssignmentConfigurationResponse,
    GetApplicationAssignmentConfigurationResponseDict,
)
from .get_application_authentication_method_request import (
    GetApplicationAuthenticationMethodRequest,
    GetApplicationAuthenticationMethodRequestDict,
)
from .get_application_authentication_method_response import (
    GetApplicationAuthenticationMethodResponse,
    GetApplicationAuthenticationMethodResponseDict,
)
from .get_application_grant_request import GetApplicationGrantRequest, GetApplicationGrantRequestDict
from .get_application_grant_response import GetApplicationGrantResponse, GetApplicationGrantResponseDict
from .get_application_session_configuration_request import (
    GetApplicationSessionConfigurationRequest,
    GetApplicationSessionConfigurationRequestDict,
)
from .get_application_session_configuration_response import (
    GetApplicationSessionConfigurationResponse,
    GetApplicationSessionConfigurationResponseDict,
)
from .get_group_id_request import GetGroupIdRequest, GetGroupIdRequestDict
from .get_group_id_response import GetGroupIdResponse, GetGroupIdResponseDict
from .get_group_membership_id_request import GetGroupMembershipIdRequest, GetGroupMembershipIdRequestDict
from .get_group_membership_id_response import GetGroupMembershipIdResponse, GetGroupMembershipIdResponseDict
from .get_inline_policy_for_permission_set_request import (
    GetInlinePolicyForPermissionSetRequest,
    GetInlinePolicyForPermissionSetRequestDict,
)
from .get_inline_policy_for_permission_set_response import (
    GetInlinePolicyForPermissionSetResponse,
    GetInlinePolicyForPermissionSetResponseDict,
)
from .get_permissions_boundary_for_permission_set_request import (
    GetPermissionsBoundaryForPermissionSetRequest,
    GetPermissionsBoundaryForPermissionSetRequestDict,
)
from .get_permissions_boundary_for_permission_set_response import (
    GetPermissionsBoundaryForPermissionSetResponse,
    GetPermissionsBoundaryForPermissionSetResponseDict,
)
from .get_role_credentials_response import GetRoleCredentialsResponse, GetRoleCredentialsResponseDict
from .get_user_id_request import GetUserIdRequest, GetUserIdRequestDict
from .get_user_id_response import GetUserIdResponse, GetUserIdResponseDict
from .grant import Grant, GrantDict
from .grant_item import GrantItem, GrantItemDict
from .group import Group, GroupDict
from .group_membership import GroupMembership, GroupMembershipDict
from .group_membership_existence_result import GroupMembershipExistenceResult, GroupMembershipExistenceResultDict
from .iam_authentication_method import IamAuthenticationMethod, IamAuthenticationMethodDict
from .identity_store import IdentityStore, IdentityStoreDict
from .identitystore_access_denied_exception import (
    IdentitystoreAccessDeniedException,
    IdentitystoreAccessDeniedExceptionDict,
)
from .identitystore_access_denied_exception_aws_single_sign_on_operations_api import (
    IdentitystoreAccessDeniedExceptionAwsSingleSignOnOperationsApi,
    IdentitystoreAccessDeniedExceptionAwsSingleSignOnOperationsApiDict,
)
from .identitystore_access_denied_exception_error import (
    IdentitystoreAccessDeniedExceptionError,
    IdentitystoreAccessDeniedExceptionErrorDict,
)
from .identitystore_access_denied_exception_error_aws_single_sign_on_operations_api import (
    IdentitystoreAccessDeniedExceptionErrorAwsSingleSignOnOperationsApi,
    IdentitystoreAccessDeniedExceptionErrorAwsSingleSignOnOperationsApiDict,
)
from .identitystore_conflict_exception import IdentitystoreConflictException, IdentitystoreConflictExceptionDict
from .identitystore_conflict_exception_error import (
    IdentitystoreConflictExceptionError,
    IdentitystoreConflictExceptionErrorDict,
)
from .identitystore_internal_server_exception import (
    IdentitystoreInternalServerException,
    IdentitystoreInternalServerExceptionDict,
)
from .identitystore_internal_server_exception_error import (
    IdentitystoreInternalServerExceptionError,
    IdentitystoreInternalServerExceptionErrorDict,
)
from .identitystore_resource_not_found_exception import (
    IdentitystoreResourceNotFoundException,
    IdentitystoreResourceNotFoundExceptionDict,
)
from .identitystore_resource_not_found_exception_error import (
    IdentitystoreResourceNotFoundExceptionError,
    IdentitystoreResourceNotFoundExceptionErrorDict,
)
from .identitystore_service_quota_exceeded_exception import (
    IdentitystoreServiceQuotaExceededException,
    IdentitystoreServiceQuotaExceededExceptionDict,
)
from .identitystore_service_quota_exceeded_exception_error import (
    IdentitystoreServiceQuotaExceededExceptionError,
    IdentitystoreServiceQuotaExceededExceptionErrorDict,
)
from .identitystore_throttling_exception import IdentitystoreThrottlingException, IdentitystoreThrottlingExceptionDict
from .identitystore_throttling_exception_error import (
    IdentitystoreThrottlingExceptionError,
    IdentitystoreThrottlingExceptionErrorDict,
)
from .identitystore_validation_exception import IdentitystoreValidationException, IdentitystoreValidationExceptionDict
from .identitystore_validation_exception_error import (
    IdentitystoreValidationExceptionError,
    IdentitystoreValidationExceptionErrorDict,
)
from .instance_access_control_attribute_configuration import (
    InstanceAccessControlAttributeConfiguration,
    InstanceAccessControlAttributeConfigurationDict,
)
from .instance_metadata import InstanceMetadata, InstanceMetadataDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_client_exception import InvalidClientException, InvalidClientExceptionDict
from .invalid_client_exception_error import InvalidClientExceptionError, InvalidClientExceptionErrorDict
from .invalid_client_metadata_exception import InvalidClientMetadataException, InvalidClientMetadataExceptionDict
from .invalid_client_metadata_exception_error import (
    InvalidClientMetadataExceptionError,
    InvalidClientMetadataExceptionErrorDict,
)
from .invalid_request_exception import InvalidRequestException, InvalidRequestExceptionDict
from .invalid_request_exception_error import InvalidRequestExceptionError, InvalidRequestExceptionErrorDict
from .is_member_in_groups_request import IsMemberInGroupsRequest, IsMemberInGroupsRequestDict
from .is_member_in_groups_response import IsMemberInGroupsResponse, IsMemberInGroupsResponseDict
from .jwt_bearer_grant import JwtBearerGrant, JwtBearerGrantDict
from .list_account_assignment_creation_status_request import (
    ListAccountAssignmentCreationStatusRequest,
    ListAccountAssignmentCreationStatusRequestDict,
)
from .list_account_assignment_creation_status_response import (
    ListAccountAssignmentCreationStatusResponse,
    ListAccountAssignmentCreationStatusResponseDict,
)
from .list_account_assignment_deletion_status_request import (
    ListAccountAssignmentDeletionStatusRequest,
    ListAccountAssignmentDeletionStatusRequestDict,
)
from .list_account_assignment_deletion_status_response import (
    ListAccountAssignmentDeletionStatusResponse,
    ListAccountAssignmentDeletionStatusResponseDict,
)
from .list_account_assignments_filter import ListAccountAssignmentsFilter, ListAccountAssignmentsFilterDict
from .list_account_assignments_for_principal_request import (
    ListAccountAssignmentsForPrincipalRequest,
    ListAccountAssignmentsForPrincipalRequestDict,
)
from .list_account_assignments_for_principal_response import (
    ListAccountAssignmentsForPrincipalResponse,
    ListAccountAssignmentsForPrincipalResponseDict,
)
from .list_account_assignments_request import ListAccountAssignmentsRequest, ListAccountAssignmentsRequestDict
from .list_account_assignments_response import ListAccountAssignmentsResponse, ListAccountAssignmentsResponseDict
from .list_account_roles_response import ListAccountRolesResponse, ListAccountRolesResponseDict
from .list_accounts_for_provisioned_permission_set_request import (
    ListAccountsForProvisionedPermissionSetRequest,
    ListAccountsForProvisionedPermissionSetRequestDict,
)
from .list_accounts_for_provisioned_permission_set_response import (
    ListAccountsForProvisionedPermissionSetResponse,
    ListAccountsForProvisionedPermissionSetResponseDict,
)
from .list_accounts_response import ListAccountsResponse, ListAccountsResponseDict
from .list_application_access_scopes_request import (
    ListApplicationAccessScopesRequest,
    ListApplicationAccessScopesRequestDict,
)
from .list_application_access_scopes_response import (
    ListApplicationAccessScopesResponse,
    ListApplicationAccessScopesResponseDict,
)
from .list_application_assignments_filter import ListApplicationAssignmentsFilter, ListApplicationAssignmentsFilterDict
from .list_application_assignments_for_principal_request import (
    ListApplicationAssignmentsForPrincipalRequest,
    ListApplicationAssignmentsForPrincipalRequestDict,
)
from .list_application_assignments_for_principal_response import (
    ListApplicationAssignmentsForPrincipalResponse,
    ListApplicationAssignmentsForPrincipalResponseDict,
)
from .list_application_assignments_request import (
    ListApplicationAssignmentsRequest,
    ListApplicationAssignmentsRequestDict,
)
from .list_application_assignments_response import (
    ListApplicationAssignmentsResponse,
    ListApplicationAssignmentsResponseDict,
)
from .list_application_authentication_methods_request import (
    ListApplicationAuthenticationMethodsRequest,
    ListApplicationAuthenticationMethodsRequestDict,
)
from .list_application_authentication_methods_response import (
    ListApplicationAuthenticationMethodsResponse,
    ListApplicationAuthenticationMethodsResponseDict,
)
from .list_application_grants_request import ListApplicationGrantsRequest, ListApplicationGrantsRequestDict
from .list_application_grants_response import ListApplicationGrantsResponse, ListApplicationGrantsResponseDict
from .list_application_providers_request import ListApplicationProvidersRequest, ListApplicationProvidersRequestDict
from .list_application_providers_response import ListApplicationProvidersResponse, ListApplicationProvidersResponseDict
from .list_applications_filter import ListApplicationsFilter, ListApplicationsFilterDict
from .list_applications_request import ListApplicationsRequest, ListApplicationsRequestDict
from .list_applications_response import ListApplicationsResponse, ListApplicationsResponseDict
from .list_customer_managed_policy_references_in_permission_set_request import (
    ListCustomerManagedPolicyReferencesInPermissionSetRequest,
    ListCustomerManagedPolicyReferencesInPermissionSetRequestDict,
)
from .list_customer_managed_policy_references_in_permission_set_response import (
    ListCustomerManagedPolicyReferencesInPermissionSetResponse,
    ListCustomerManagedPolicyReferencesInPermissionSetResponseDict,
)
from .list_group_memberships_for_member_request import (
    ListGroupMembershipsForMemberRequest,
    ListGroupMembershipsForMemberRequestDict,
)
from .list_group_memberships_for_member_response import (
    ListGroupMembershipsForMemberResponse,
    ListGroupMembershipsForMemberResponseDict,
)
from .list_group_memberships_request import ListGroupMembershipsRequest, ListGroupMembershipsRequestDict
from .list_group_memberships_response import ListGroupMembershipsResponse, ListGroupMembershipsResponseDict
from .list_groups_request import ListGroupsRequest, ListGroupsRequestDict
from .list_groups_response import ListGroupsResponse, ListGroupsResponseDict
from .list_identity_stores_request import ListIdentityStoresRequest, ListIdentityStoresRequestDict
from .list_identity_stores_response import ListIdentityStoresResponse, ListIdentityStoresResponseDict
from .list_instances_request import ListInstancesRequest, ListInstancesRequestDict
from .list_instances_response import ListInstancesResponse, ListInstancesResponseDict
from .list_managed_policies_in_permission_set_request import (
    ListManagedPoliciesInPermissionSetRequest,
    ListManagedPoliciesInPermissionSetRequestDict,
)
from .list_managed_policies_in_permission_set_response import (
    ListManagedPoliciesInPermissionSetResponse,
    ListManagedPoliciesInPermissionSetResponseDict,
)
from .list_permission_set_provisioning_status_request import (
    ListPermissionSetProvisioningStatusRequest,
    ListPermissionSetProvisioningStatusRequestDict,
)
from .list_permission_set_provisioning_status_response import (
    ListPermissionSetProvisioningStatusResponse,
    ListPermissionSetProvisioningStatusResponseDict,
)
from .list_permission_sets_provisioned_to_account_request import (
    ListPermissionSetsProvisionedToAccountRequest,
    ListPermissionSetsProvisionedToAccountRequestDict,
)
from .list_permission_sets_provisioned_to_account_response import (
    ListPermissionSetsProvisionedToAccountResponse,
    ListPermissionSetsProvisionedToAccountResponseDict,
)
from .list_permission_sets_request import ListPermissionSetsRequest, ListPermissionSetsRequestDict
from .list_permission_sets_response import ListPermissionSetsResponse, ListPermissionSetsResponseDict
from .list_regions_request import ListRegionsRequest, ListRegionsRequestDict
from .list_regions_response import ListRegionsResponse, ListRegionsResponseDict
from .list_tags_for_resource_request import ListTagsForResourceRequest, ListTagsForResourceRequestDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_trusted_token_issuers_request import ListTrustedTokenIssuersRequest, ListTrustedTokenIssuersRequestDict
from .list_trusted_token_issuers_response import ListTrustedTokenIssuersResponse, ListTrustedTokenIssuersResponseDict
from .list_users_request import ListUsersRequest, ListUsersRequestDict
from .list_users_response import ListUsersResponse, ListUsersResponseDict
from .member_id import MemberId, MemberIdDict
from .name import Name, NameDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .network_configuration_details import NetworkConfigurationDetails, NetworkConfigurationDetailsDict
from .oidc_access_denied_exception import OidcAccessDeniedException, OidcAccessDeniedExceptionDict
from .oidc_access_denied_exception_error import OidcAccessDeniedExceptionError, OidcAccessDeniedExceptionErrorDict
from .oidc_internal_server_exception import OidcInternalServerException, OidcInternalServerExceptionDict
from .oidc_internal_server_exception_error import OidcInternalServerExceptionError, OidcInternalServerExceptionErrorDict
from .oidc_invalid_request_exception import OidcInvalidRequestException, OidcInvalidRequestExceptionDict
from .oidc_invalid_request_exception_error import OidcInvalidRequestExceptionError, OidcInvalidRequestExceptionErrorDict
from .oidc_jwt_configuration import OidcJwtConfiguration, OidcJwtConfigurationDict
from .oidc_jwt_update_configuration import OidcJwtUpdateConfiguration, OidcJwtUpdateConfigurationDict
from .operation_status_filter import OperationStatusFilter, OperationStatusFilterDict
from .permission_set import PermissionSet, PermissionSetDict
from .permission_set_provisioning_status import PermissionSetProvisioningStatus, PermissionSetProvisioningStatusDict
from .permission_set_provisioning_status_metadata import (
    PermissionSetProvisioningStatusMetadata,
    PermissionSetProvisioningStatusMetadataDict,
)
from .permissions_boundary import PermissionsBoundary, PermissionsBoundaryDict
from .phone_number import PhoneNumber, PhoneNumberDict
from .photo import Photo, PhotoDict
from .portal_options import PortalOptions, PortalOptionsDict
from .provision_permission_set_request import ProvisionPermissionSetRequest, ProvisionPermissionSetRequestDict
from .provision_permission_set_response import ProvisionPermissionSetResponse, ProvisionPermissionSetResponseDict
from .put_application_access_scope_request import PutApplicationAccessScopeRequest, PutApplicationAccessScopeRequestDict
from .put_application_assignment_configuration_request import (
    PutApplicationAssignmentConfigurationRequest,
    PutApplicationAssignmentConfigurationRequestDict,
)
from .put_application_authentication_method_request import (
    PutApplicationAuthenticationMethodRequest,
    PutApplicationAuthenticationMethodRequestDict,
)
from .put_application_grant_request import PutApplicationGrantRequest, PutApplicationGrantRequestDict
from .put_application_session_configuration_request import (
    PutApplicationSessionConfigurationRequest,
    PutApplicationSessionConfigurationRequestDict,
)
from .put_inline_policy_to_permission_set_request import (
    PutInlinePolicyToPermissionSetRequest,
    PutInlinePolicyToPermissionSetRequestDict,
)
from .put_permissions_boundary_to_permission_set_request import (
    PutPermissionsBoundaryToPermissionSetRequest,
    PutPermissionsBoundaryToPermissionSetRequestDict,
)
from .region_metadata import RegionMetadata, RegionMetadataDict
from .register_client_response import RegisterClientResponse, RegisterClientResponseDict
from .remove_region_request import RemoveRegionRequest, RemoveRegionRequestDict
from .remove_region_response import RemoveRegionResponse, RemoveRegionResponseDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_server_config import ResourceServerConfig, ResourceServerConfigDict
from .resource_server_scope_details import ResourceServerScopeDetails, ResourceServerScopeDetailsDict
from .role import Role, RoleDict
from .role_credentials import RoleCredentials, RoleCredentialsDict
from .role_info import RoleInfo, RoleInfoDict
from .scope_details import ScopeDetails, ScopeDetailsDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .sign_in_options import SignInOptions, SignInOptionsDict
from .sso_resource_not_found_exception import SsoResourceNotFoundException, SsoResourceNotFoundExceptionDict
from .sso_resource_not_found_exception_aws_single_sign_on_operations_api import (
    SsoResourceNotFoundExceptionAwsSingleSignOnOperationsApi,
    SsoResourceNotFoundExceptionAwsSingleSignOnOperationsApiDict,
)
from .sso_resource_not_found_exception_error import (
    SsoResourceNotFoundExceptionError,
    SsoResourceNotFoundExceptionErrorDict,
)
from .sso_resource_not_found_exception_error_aws_single_sign_on_operations_api import (
    SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApi,
    SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApiDict,
)
from .start_device_authorization_response import StartDeviceAuthorizationResponse, StartDeviceAuthorizationResponseDict
from .tag_model import TagModel, TagModelDict
from .tag_resource_request import TagResourceRequest, TagResourceRequestDict
from .throttling_exception import ThrottlingException, ThrottlingExceptionDict
from .throttling_exception_error import ThrottlingExceptionError, ThrottlingExceptionErrorDict
from .token_aws_iam_t_request import TokenAwsIamTRequest, TokenAwsIamTRequestDict
from .token_request import TokenRequest, TokenRequestDict
from .too_many_requests_exception import TooManyRequestsException, TooManyRequestsExceptionDict
from .too_many_requests_exception_error import TooManyRequestsExceptionError, TooManyRequestsExceptionErrorDict
from .trusted_token_issuer_configuration import TrustedTokenIssuerConfiguration, TrustedTokenIssuerConfigurationDict
from .trusted_token_issuer_metadata import TrustedTokenIssuerMetadata, TrustedTokenIssuerMetadataDict
from .trusted_token_issuer_update_configuration import (
    TrustedTokenIssuerUpdateConfiguration,
    TrustedTokenIssuerUpdateConfigurationDict,
)
from .unauthorized_exception import UnauthorizedException, UnauthorizedExceptionDict
from .unauthorized_exception_error import UnauthorizedExceptionError, UnauthorizedExceptionErrorDict
from .unique_attribute import UniqueAttribute, UniqueAttributeDict
from .untag_resource_request import UntagResourceRequest, UntagResourceRequestDict
from .update_application_portal_options import UpdateApplicationPortalOptions, UpdateApplicationPortalOptionsDict
from .update_application_request import UpdateApplicationRequest, UpdateApplicationRequestDict
from .update_group_request import UpdateGroupRequest, UpdateGroupRequestDict
from .update_group_response import UpdateGroupResponse, UpdateGroupResponseDict
from .update_identity_store_request import UpdateIdentityStoreRequest, UpdateIdentityStoreRequestDict
from .update_identity_store_response import UpdateIdentityStoreResponse, UpdateIdentityStoreResponseDict
from .update_instance_access_control_attribute_configuration_request import (
    UpdateInstanceAccessControlAttributeConfigurationRequest,
    UpdateInstanceAccessControlAttributeConfigurationRequestDict,
)
from .update_instance_request import UpdateInstanceRequest, UpdateInstanceRequestDict
from .update_permission_set_request import UpdatePermissionSetRequest, UpdatePermissionSetRequestDict
from .update_trusted_token_issuer_request import UpdateTrustedTokenIssuerRequest, UpdateTrustedTokenIssuerRequestDict
from .update_user_request import UpdateUserRequest, UpdateUserRequestDict
from .update_user_response import UpdateUserResponse, UpdateUserResponseDict
from .user import User, UserDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict

__all__ = [
    "enums",
    "AccessControlAttribute",
    "AccessControlAttributeDict",
    "AccessControlAttributeValue",
    "AccessControlAttributeValueDict",
    "AccessDeniedException",
    "AccessDeniedExceptionDict",
    "AccessDeniedExceptionError",
    "AccessDeniedExceptionErrorDict",
    "AccountAssignment",
    "AccountAssignmentDict",
    "AccountAssignmentForPrincipal",
    "AccountAssignmentForPrincipalDict",
    "AccountAssignmentOperationStatus",
    "AccountAssignmentOperationStatusDict",
    "AccountAssignmentOperationStatusMetadata",
    "AccountAssignmentOperationStatusMetadataDict",
    "AccountInfo",
    "AccountInfoDict",
    "AddRegionRequest",
    "AddRegionRequestDict",
    "AddRegionResponse",
    "AddRegionResponseDict",
    "Address",
    "AddressDict",
    "AlternateIdentifier",
    "AlternateIdentifierDict",
    "Application",
    "ApplicationAssignment",
    "ApplicationAssignmentDict",
    "ApplicationAssignmentForPrincipal",
    "ApplicationAssignmentForPrincipalDict",
    "ApplicationDict",
    "ApplicationProvider",
    "ApplicationProviderDict",
    "AttachCustomerManagedPolicyReferenceToPermissionSetRequest",
    "AttachCustomerManagedPolicyReferenceToPermissionSetRequestDict",
    "AttachManagedPolicyToPermissionSetRequest",
    "AttachManagedPolicyToPermissionSetRequestDict",
    "AttachedManagedPolicy",
    "AttachedManagedPolicyDict",
    "AttributeOperation",
    "AttributeOperationDict",
    "AuthenticationMethod",
    "AuthenticationMethodDict",
    "AuthenticationMethodItem",
    "AuthenticationMethodItemDict",
    "AuthorizationCodeGrant",
    "AuthorizationCodeGrantDict",
    "AuthorizedTokenIssuer",
    "AuthorizedTokenIssuerDict",
    "AwsAdditionalDetails",
    "AwsAdditionalDetailsDict",
    "ClientRegisterRequest",
    "ClientRegisterRequestDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "CreateAccountAssignmentRequest",
    "CreateAccountAssignmentRequestDict",
    "CreateAccountAssignmentResponse",
    "CreateAccountAssignmentResponseDict",
    "CreateApplicationAssignmentRequest",
    "CreateApplicationAssignmentRequestDict",
    "CreateApplicationRequest",
    "CreateApplicationRequestDict",
    "CreateApplicationResponse",
    "CreateApplicationResponseDict",
    "CreateGroupMembershipRequest",
    "CreateGroupMembershipRequestDict",
    "CreateGroupMembershipResponse",
    "CreateGroupMembershipResponseDict",
    "CreateGroupRequest",
    "CreateGroupRequestDict",
    "CreateGroupResponse",
    "CreateGroupResponseDict",
    "CreateInstanceAccessControlAttributeConfigurationRequest",
    "CreateInstanceAccessControlAttributeConfigurationRequestDict",
    "CreateInstanceRequest",
    "CreateInstanceRequestDict",
    "CreateInstanceResponse",
    "CreateInstanceResponseDict",
    "CreatePermissionSetRequest",
    "CreatePermissionSetRequestDict",
    "CreatePermissionSetResponse",
    "CreatePermissionSetResponseDict",
    "CreateTokenResponse",
    "CreateTokenResponseDict",
    "CreateTokenWithIamResponse",
    "CreateTokenWithIamResponseDict",
    "CreateTrustedTokenIssuerRequest",
    "CreateTrustedTokenIssuerRequestDict",
    "CreateTrustedTokenIssuerResponse",
    "CreateTrustedTokenIssuerResponseDict",
    "CreateUserRequest",
    "CreateUserRequestDict",
    "CreateUserResponse",
    "CreateUserResponseDict",
    "CustomerManagedPolicyReference",
    "CustomerManagedPolicyReferenceDict",
    "DeleteAccountAssignmentRequest",
    "DeleteAccountAssignmentRequestDict",
    "DeleteAccountAssignmentResponse",
    "DeleteAccountAssignmentResponseDict",
    "DeleteApplicationAccessScopeRequest",
    "DeleteApplicationAccessScopeRequestDict",
    "DeleteApplicationAssignmentRequest",
    "DeleteApplicationAssignmentRequestDict",
    "DeleteApplicationAuthenticationMethodRequest",
    "DeleteApplicationAuthenticationMethodRequestDict",
    "DeleteApplicationGrantRequest",
    "DeleteApplicationGrantRequestDict",
    "DeleteApplicationRequest",
    "DeleteApplicationRequestDict",
    "DeleteGroupMembershipRequest",
    "DeleteGroupMembershipRequestDict",
    "DeleteGroupRequest",
    "DeleteGroupRequestDict",
    "DeleteInlinePolicyFromPermissionSetRequest",
    "DeleteInlinePolicyFromPermissionSetRequestDict",
    "DeleteInstanceAccessControlAttributeConfigurationRequest",
    "DeleteInstanceAccessControlAttributeConfigurationRequestDict",
    "DeleteInstanceRequest",
    "DeleteInstanceRequestDict",
    "DeletePermissionSetRequest",
    "DeletePermissionSetRequestDict",
    "DeletePermissionsBoundaryFromPermissionSetRequest",
    "DeletePermissionsBoundaryFromPermissionSetRequestDict",
    "DeleteTrustedTokenIssuerRequest",
    "DeleteTrustedTokenIssuerRequestDict",
    "DeleteUserRequest",
    "DeleteUserRequestDict",
    "DescribeAccountAssignmentCreationStatusRequest",
    "DescribeAccountAssignmentCreationStatusRequestDict",
    "DescribeAccountAssignmentCreationStatusResponse",
    "DescribeAccountAssignmentCreationStatusResponseDict",
    "DescribeAccountAssignmentDeletionStatusRequest",
    "DescribeAccountAssignmentDeletionStatusRequestDict",
    "DescribeAccountAssignmentDeletionStatusResponse",
    "DescribeAccountAssignmentDeletionStatusResponseDict",
    "DescribeApplicationAssignmentRequest",
    "DescribeApplicationAssignmentRequestDict",
    "DescribeApplicationAssignmentResponse",
    "DescribeApplicationAssignmentResponseDict",
    "DescribeApplicationProviderRequest",
    "DescribeApplicationProviderRequestDict",
    "DescribeApplicationProviderResponse",
    "DescribeApplicationProviderResponseDict",
    "DescribeApplicationRequest",
    "DescribeApplicationRequestDict",
    "DescribeApplicationResponse",
    "DescribeApplicationResponseDict",
    "DescribeGroupMembershipRequest",
    "DescribeGroupMembershipRequestDict",
    "DescribeGroupMembershipResponse",
    "DescribeGroupMembershipResponseDict",
    "DescribeGroupRequest",
    "DescribeGroupRequestDict",
    "DescribeGroupResponse",
    "DescribeGroupResponseDict",
    "DescribeIdentityStoreRequest",
    "DescribeIdentityStoreRequestDict",
    "DescribeIdentityStoreResponse",
    "DescribeIdentityStoreResponseDict",
    "DescribeInstanceAccessControlAttributeConfigurationRequest",
    "DescribeInstanceAccessControlAttributeConfigurationRequestDict",
    "DescribeInstanceAccessControlAttributeConfigurationResponse",
    "DescribeInstanceAccessControlAttributeConfigurationResponseDict",
    "DescribeInstanceRequest",
    "DescribeInstanceRequestDict",
    "DescribeInstanceResponse",
    "DescribeInstanceResponseDict",
    "DescribePermissionSetProvisioningStatusRequest",
    "DescribePermissionSetProvisioningStatusRequestDict",
    "DescribePermissionSetProvisioningStatusResponse",
    "DescribePermissionSetProvisioningStatusResponseDict",
    "DescribePermissionSetRequest",
    "DescribePermissionSetRequestDict",
    "DescribePermissionSetResponse",
    "DescribePermissionSetResponseDict",
    "DescribeRegionRequest",
    "DescribeRegionRequestDict",
    "DescribeRegionResponse",
    "DescribeRegionResponseDict",
    "DescribeTrustedTokenIssuerRequest",
    "DescribeTrustedTokenIssuerRequestDict",
    "DescribeTrustedTokenIssuerResponse",
    "DescribeTrustedTokenIssuerResponseDict",
    "DescribeUserRequest",
    "DescribeUserRequestDict",
    "DescribeUserResponse",
    "DescribeUserResponseDict",
    "DetachCustomerManagedPolicyReferenceFromPermissionSetRequest",
    "DetachCustomerManagedPolicyReferenceFromPermissionSetRequestDict",
    "DetachManagedPolicyFromPermissionSetRequest",
    "DetachManagedPolicyFromPermissionSetRequestDict",
    "DeviceAuthorizationRequest",
    "DeviceAuthorizationRequestDict",
    "DisplayData",
    "DisplayDataDict",
    "Email",
    "EmailDict",
    "EncryptionConfiguration",
    "EncryptionConfigurationDetails",
    "EncryptionConfigurationDetailsDict",
    "EncryptionConfigurationDict",
    "ExternalId",
    "ExternalIdDict",
    "Filter",
    "FilterDict",
    "GetApplicationAccessScopeRequest",
    "GetApplicationAccessScopeRequestDict",
    "GetApplicationAccessScopeResponse",
    "GetApplicationAccessScopeResponseDict",
    "GetApplicationAssignmentConfigurationRequest",
    "GetApplicationAssignmentConfigurationRequestDict",
    "GetApplicationAssignmentConfigurationResponse",
    "GetApplicationAssignmentConfigurationResponseDict",
    "GetApplicationAuthenticationMethodRequest",
    "GetApplicationAuthenticationMethodRequestDict",
    "GetApplicationAuthenticationMethodResponse",
    "GetApplicationAuthenticationMethodResponseDict",
    "GetApplicationGrantRequest",
    "GetApplicationGrantRequestDict",
    "GetApplicationGrantResponse",
    "GetApplicationGrantResponseDict",
    "GetApplicationSessionConfigurationRequest",
    "GetApplicationSessionConfigurationRequestDict",
    "GetApplicationSessionConfigurationResponse",
    "GetApplicationSessionConfigurationResponseDict",
    "GetGroupIdRequest",
    "GetGroupIdRequestDict",
    "GetGroupIdResponse",
    "GetGroupIdResponseDict",
    "GetGroupMembershipIdRequest",
    "GetGroupMembershipIdRequestDict",
    "GetGroupMembershipIdResponse",
    "GetGroupMembershipIdResponseDict",
    "GetInlinePolicyForPermissionSetRequest",
    "GetInlinePolicyForPermissionSetRequestDict",
    "GetInlinePolicyForPermissionSetResponse",
    "GetInlinePolicyForPermissionSetResponseDict",
    "GetPermissionsBoundaryForPermissionSetRequest",
    "GetPermissionsBoundaryForPermissionSetRequestDict",
    "GetPermissionsBoundaryForPermissionSetResponse",
    "GetPermissionsBoundaryForPermissionSetResponseDict",
    "GetRoleCredentialsResponse",
    "GetRoleCredentialsResponseDict",
    "GetUserIdRequest",
    "GetUserIdRequestDict",
    "GetUserIdResponse",
    "GetUserIdResponseDict",
    "Grant",
    "GrantDict",
    "GrantItem",
    "GrantItemDict",
    "Group",
    "GroupDict",
    "GroupMembership",
    "GroupMembershipDict",
    "GroupMembershipExistenceResult",
    "GroupMembershipExistenceResultDict",
    "IamAuthenticationMethod",
    "IamAuthenticationMethodDict",
    "IdentityStore",
    "IdentityStoreDict",
    "IdentitystoreAccessDeniedException",
    "IdentitystoreAccessDeniedExceptionAwsSingleSignOnOperationsApi",
    "IdentitystoreAccessDeniedExceptionAwsSingleSignOnOperationsApiDict",
    "IdentitystoreAccessDeniedExceptionDict",
    "IdentitystoreAccessDeniedExceptionError",
    "IdentitystoreAccessDeniedExceptionErrorAwsSingleSignOnOperationsApi",
    "IdentitystoreAccessDeniedExceptionErrorAwsSingleSignOnOperationsApiDict",
    "IdentitystoreAccessDeniedExceptionErrorDict",
    "IdentitystoreConflictException",
    "IdentitystoreConflictExceptionDict",
    "IdentitystoreConflictExceptionError",
    "IdentitystoreConflictExceptionErrorDict",
    "IdentitystoreInternalServerException",
    "IdentitystoreInternalServerExceptionDict",
    "IdentitystoreInternalServerExceptionError",
    "IdentitystoreInternalServerExceptionErrorDict",
    "IdentitystoreResourceNotFoundException",
    "IdentitystoreResourceNotFoundExceptionDict",
    "IdentitystoreResourceNotFoundExceptionError",
    "IdentitystoreResourceNotFoundExceptionErrorDict",
    "IdentitystoreServiceQuotaExceededException",
    "IdentitystoreServiceQuotaExceededExceptionDict",
    "IdentitystoreServiceQuotaExceededExceptionError",
    "IdentitystoreServiceQuotaExceededExceptionErrorDict",
    "IdentitystoreThrottlingException",
    "IdentitystoreThrottlingExceptionDict",
    "IdentitystoreThrottlingExceptionError",
    "IdentitystoreThrottlingExceptionErrorDict",
    "IdentitystoreValidationException",
    "IdentitystoreValidationExceptionDict",
    "IdentitystoreValidationExceptionError",
    "IdentitystoreValidationExceptionErrorDict",
    "InstanceAccessControlAttributeConfiguration",
    "InstanceAccessControlAttributeConfigurationDict",
    "InstanceMetadata",
    "InstanceMetadataDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidClientException",
    "InvalidClientExceptionDict",
    "InvalidClientExceptionError",
    "InvalidClientExceptionErrorDict",
    "InvalidClientMetadataException",
    "InvalidClientMetadataExceptionDict",
    "InvalidClientMetadataExceptionError",
    "InvalidClientMetadataExceptionErrorDict",
    "InvalidRequestException",
    "InvalidRequestExceptionDict",
    "InvalidRequestExceptionError",
    "InvalidRequestExceptionErrorDict",
    "IsMemberInGroupsRequest",
    "IsMemberInGroupsRequestDict",
    "IsMemberInGroupsResponse",
    "IsMemberInGroupsResponseDict",
    "JwtBearerGrant",
    "JwtBearerGrantDict",
    "ListAccountAssignmentCreationStatusRequest",
    "ListAccountAssignmentCreationStatusRequestDict",
    "ListAccountAssignmentCreationStatusResponse",
    "ListAccountAssignmentCreationStatusResponseDict",
    "ListAccountAssignmentDeletionStatusRequest",
    "ListAccountAssignmentDeletionStatusRequestDict",
    "ListAccountAssignmentDeletionStatusResponse",
    "ListAccountAssignmentDeletionStatusResponseDict",
    "ListAccountAssignmentsFilter",
    "ListAccountAssignmentsFilterDict",
    "ListAccountAssignmentsForPrincipalRequest",
    "ListAccountAssignmentsForPrincipalRequestDict",
    "ListAccountAssignmentsForPrincipalResponse",
    "ListAccountAssignmentsForPrincipalResponseDict",
    "ListAccountAssignmentsRequest",
    "ListAccountAssignmentsRequestDict",
    "ListAccountAssignmentsResponse",
    "ListAccountAssignmentsResponseDict",
    "ListAccountRolesResponse",
    "ListAccountRolesResponseDict",
    "ListAccountsForProvisionedPermissionSetRequest",
    "ListAccountsForProvisionedPermissionSetRequestDict",
    "ListAccountsForProvisionedPermissionSetResponse",
    "ListAccountsForProvisionedPermissionSetResponseDict",
    "ListAccountsResponse",
    "ListAccountsResponseDict",
    "ListApplicationAccessScopesRequest",
    "ListApplicationAccessScopesRequestDict",
    "ListApplicationAccessScopesResponse",
    "ListApplicationAccessScopesResponseDict",
    "ListApplicationAssignmentsFilter",
    "ListApplicationAssignmentsFilterDict",
    "ListApplicationAssignmentsForPrincipalRequest",
    "ListApplicationAssignmentsForPrincipalRequestDict",
    "ListApplicationAssignmentsForPrincipalResponse",
    "ListApplicationAssignmentsForPrincipalResponseDict",
    "ListApplicationAssignmentsRequest",
    "ListApplicationAssignmentsRequestDict",
    "ListApplicationAssignmentsResponse",
    "ListApplicationAssignmentsResponseDict",
    "ListApplicationAuthenticationMethodsRequest",
    "ListApplicationAuthenticationMethodsRequestDict",
    "ListApplicationAuthenticationMethodsResponse",
    "ListApplicationAuthenticationMethodsResponseDict",
    "ListApplicationGrantsRequest",
    "ListApplicationGrantsRequestDict",
    "ListApplicationGrantsResponse",
    "ListApplicationGrantsResponseDict",
    "ListApplicationProvidersRequest",
    "ListApplicationProvidersRequestDict",
    "ListApplicationProvidersResponse",
    "ListApplicationProvidersResponseDict",
    "ListApplicationsFilter",
    "ListApplicationsFilterDict",
    "ListApplicationsRequest",
    "ListApplicationsRequestDict",
    "ListApplicationsResponse",
    "ListApplicationsResponseDict",
    "ListCustomerManagedPolicyReferencesInPermissionSetRequest",
    "ListCustomerManagedPolicyReferencesInPermissionSetRequestDict",
    "ListCustomerManagedPolicyReferencesInPermissionSetResponse",
    "ListCustomerManagedPolicyReferencesInPermissionSetResponseDict",
    "ListGroupMembershipsForMemberRequest",
    "ListGroupMembershipsForMemberRequestDict",
    "ListGroupMembershipsForMemberResponse",
    "ListGroupMembershipsForMemberResponseDict",
    "ListGroupMembershipsRequest",
    "ListGroupMembershipsRequestDict",
    "ListGroupMembershipsResponse",
    "ListGroupMembershipsResponseDict",
    "ListGroupsRequest",
    "ListGroupsRequestDict",
    "ListGroupsResponse",
    "ListGroupsResponseDict",
    "ListIdentityStoresRequest",
    "ListIdentityStoresRequestDict",
    "ListIdentityStoresResponse",
    "ListIdentityStoresResponseDict",
    "ListInstancesRequest",
    "ListInstancesRequestDict",
    "ListInstancesResponse",
    "ListInstancesResponseDict",
    "ListManagedPoliciesInPermissionSetRequest",
    "ListManagedPoliciesInPermissionSetRequestDict",
    "ListManagedPoliciesInPermissionSetResponse",
    "ListManagedPoliciesInPermissionSetResponseDict",
    "ListPermissionSetProvisioningStatusRequest",
    "ListPermissionSetProvisioningStatusRequestDict",
    "ListPermissionSetProvisioningStatusResponse",
    "ListPermissionSetProvisioningStatusResponseDict",
    "ListPermissionSetsProvisionedToAccountRequest",
    "ListPermissionSetsProvisionedToAccountRequestDict",
    "ListPermissionSetsProvisionedToAccountResponse",
    "ListPermissionSetsProvisionedToAccountResponseDict",
    "ListPermissionSetsRequest",
    "ListPermissionSetsRequestDict",
    "ListPermissionSetsResponse",
    "ListPermissionSetsResponseDict",
    "ListRegionsRequest",
    "ListRegionsRequestDict",
    "ListRegionsResponse",
    "ListRegionsResponseDict",
    "ListTagsForResourceRequest",
    "ListTagsForResourceRequestDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListTrustedTokenIssuersRequest",
    "ListTrustedTokenIssuersRequestDict",
    "ListTrustedTokenIssuersResponse",
    "ListTrustedTokenIssuersResponseDict",
    "ListUsersRequest",
    "ListUsersRequestDict",
    "ListUsersResponse",
    "ListUsersResponseDict",
    "MemberId",
    "MemberIdDict",
    "Name",
    "NameDict",
    "NetworkConfiguration",
    "NetworkConfigurationDetails",
    "NetworkConfigurationDetailsDict",
    "NetworkConfigurationDict",
    "OidcAccessDeniedException",
    "OidcAccessDeniedExceptionDict",
    "OidcAccessDeniedExceptionError",
    "OidcAccessDeniedExceptionErrorDict",
    "OidcInternalServerException",
    "OidcInternalServerExceptionDict",
    "OidcInternalServerExceptionError",
    "OidcInternalServerExceptionErrorDict",
    "OidcInvalidRequestException",
    "OidcInvalidRequestExceptionDict",
    "OidcInvalidRequestExceptionError",
    "OidcInvalidRequestExceptionErrorDict",
    "OidcJwtConfiguration",
    "OidcJwtConfigurationDict",
    "OidcJwtUpdateConfiguration",
    "OidcJwtUpdateConfigurationDict",
    "OperationStatusFilter",
    "OperationStatusFilterDict",
    "PermissionSet",
    "PermissionSetDict",
    "PermissionSetProvisioningStatus",
    "PermissionSetProvisioningStatusDict",
    "PermissionSetProvisioningStatusMetadata",
    "PermissionSetProvisioningStatusMetadataDict",
    "PermissionsBoundary",
    "PermissionsBoundaryDict",
    "PhoneNumber",
    "PhoneNumberDict",
    "Photo",
    "PhotoDict",
    "PortalOptions",
    "PortalOptionsDict",
    "ProvisionPermissionSetRequest",
    "ProvisionPermissionSetRequestDict",
    "ProvisionPermissionSetResponse",
    "ProvisionPermissionSetResponseDict",
    "PutApplicationAccessScopeRequest",
    "PutApplicationAccessScopeRequestDict",
    "PutApplicationAssignmentConfigurationRequest",
    "PutApplicationAssignmentConfigurationRequestDict",
    "PutApplicationAuthenticationMethodRequest",
    "PutApplicationAuthenticationMethodRequestDict",
    "PutApplicationGrantRequest",
    "PutApplicationGrantRequestDict",
    "PutApplicationSessionConfigurationRequest",
    "PutApplicationSessionConfigurationRequestDict",
    "PutInlinePolicyToPermissionSetRequest",
    "PutInlinePolicyToPermissionSetRequestDict",
    "PutPermissionsBoundaryToPermissionSetRequest",
    "PutPermissionsBoundaryToPermissionSetRequestDict",
    "RegionMetadata",
    "RegionMetadataDict",
    "RegisterClientResponse",
    "RegisterClientResponseDict",
    "RemoveRegionRequest",
    "RemoveRegionRequestDict",
    "RemoveRegionResponse",
    "RemoveRegionResponseDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourceServerConfig",
    "ResourceServerConfigDict",
    "ResourceServerScopeDetails",
    "ResourceServerScopeDetailsDict",
    "Role",
    "RoleCredentials",
    "RoleCredentialsDict",
    "RoleDict",
    "RoleInfo",
    "RoleInfoDict",
    "ScopeDetails",
    "ScopeDetailsDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "SignInOptions",
    "SignInOptionsDict",
    "SsoResourceNotFoundException",
    "SsoResourceNotFoundExceptionAwsSingleSignOnOperationsApi",
    "SsoResourceNotFoundExceptionAwsSingleSignOnOperationsApiDict",
    "SsoResourceNotFoundExceptionDict",
    "SsoResourceNotFoundExceptionError",
    "SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApi",
    "SsoResourceNotFoundExceptionErrorAwsSingleSignOnOperationsApiDict",
    "SsoResourceNotFoundExceptionErrorDict",
    "StartDeviceAuthorizationResponse",
    "StartDeviceAuthorizationResponseDict",
    "TagModel",
    "TagModelDict",
    "TagResourceRequest",
    "TagResourceRequestDict",
    "ThrottlingException",
    "ThrottlingExceptionDict",
    "ThrottlingExceptionError",
    "ThrottlingExceptionErrorDict",
    "TokenAwsIamTRequest",
    "TokenAwsIamTRequestDict",
    "TokenRequest",
    "TokenRequestDict",
    "TooManyRequestsException",
    "TooManyRequestsExceptionDict",
    "TooManyRequestsExceptionError",
    "TooManyRequestsExceptionErrorDict",
    "TrustedTokenIssuerConfiguration",
    "TrustedTokenIssuerConfigurationDict",
    "TrustedTokenIssuerMetadata",
    "TrustedTokenIssuerMetadataDict",
    "TrustedTokenIssuerUpdateConfiguration",
    "TrustedTokenIssuerUpdateConfigurationDict",
    "UnauthorizedException",
    "UnauthorizedExceptionDict",
    "UnauthorizedExceptionError",
    "UnauthorizedExceptionErrorDict",
    "UniqueAttribute",
    "UniqueAttributeDict",
    "UntagResourceRequest",
    "UntagResourceRequestDict",
    "UpdateApplicationPortalOptions",
    "UpdateApplicationPortalOptionsDict",
    "UpdateApplicationRequest",
    "UpdateApplicationRequestDict",
    "UpdateGroupRequest",
    "UpdateGroupRequestDict",
    "UpdateGroupResponse",
    "UpdateGroupResponseDict",
    "UpdateIdentityStoreRequest",
    "UpdateIdentityStoreRequestDict",
    "UpdateIdentityStoreResponse",
    "UpdateIdentityStoreResponseDict",
    "UpdateInstanceAccessControlAttributeConfigurationRequest",
    "UpdateInstanceAccessControlAttributeConfigurationRequestDict",
    "UpdateInstanceRequest",
    "UpdateInstanceRequestDict",
    "UpdatePermissionSetRequest",
    "UpdatePermissionSetRequestDict",
    "UpdateTrustedTokenIssuerRequest",
    "UpdateTrustedTokenIssuerRequestDict",
    "UpdateUserRequest",
    "UpdateUserRequestDict",
    "UpdateUserResponse",
    "UpdateUserResponseDict",
    "User",
    "UserDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
]
