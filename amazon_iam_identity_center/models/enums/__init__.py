from .authentication_method_type import AuthenticationMethodType, AuthenticationMethodTypeOrStr
from .encryption_status import EncryptionStatus, EncryptionStatusOrStr
from .federation_protocol import FederationProtocol, FederationProtocolOrStr
from .federation_protocol_describe_application_provider_response import (
    FederationProtocolDescribeApplicationProviderResponse,
    FederationProtocolDescribeApplicationProviderResponseOrStr,
)
from .grant_type import GrantType, GrantTypeOrStr
from .grant_type_get_application_grant_request import (
    GrantTypeGetApplicationGrantRequest,
    GrantTypeGetApplicationGrantRequestOrStr,
)
from .grant_type_grant_item import GrantTypeGrantItem, GrantTypeGrantItemOrStr
from .grant_type_put_application_grant_request import (
    GrantTypePutApplicationGrantRequest,
    GrantTypePutApplicationGrantRequestOrStr,
)
from .jwks_retrieval_option import JwksRetrievalOption, JwksRetrievalOptionOrStr
from .key_type import KeyType, KeyTypeOrStr
from .origin import Origin, OriginOrStr
from .principal_type import PrincipalType, PrincipalTypeOrStr
from .principal_type_aws_single_sign_on_operations_api import (
    PrincipalTypeAwsSingleSignOnOperationsApi,
    PrincipalTypeAwsSingleSignOnOperationsApiOrStr,
)
from .principal_type_delete_account_assignment_request import (
    PrincipalTypeDeleteAccountAssignmentRequest,
    PrincipalTypeDeleteAccountAssignmentRequestOrStr,
)
from .principal_type_delete_application_assignment_request import (
    PrincipalTypeDeleteApplicationAssignmentRequest,
    PrincipalTypeDeleteApplicationAssignmentRequestOrStr,
)
from .principal_type_list_account_assignments_for_principal_request import (
    PrincipalTypeListAccountAssignmentsForPrincipalRequest,
    PrincipalTypeListAccountAssignmentsForPrincipalRequestOrStr,
)
from .principal_type_list_application_assignments_for_principal_request import (
    PrincipalTypeListApplicationAssignmentsForPrincipalRequest,
    PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr,
)
from .principal_type_variant_kbcdsz import PrincipalTypeVariantKbcdsz, PrincipalTypeVariantKbcdszOrStr
from .provisioning_status import ProvisioningStatus, ProvisioningStatusOrStr
from .provisioning_status_list_permission_sets_provisioned_to_account_request import (
    ProvisioningStatusListPermissionSetsProvisionedToAccountRequest,
    ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr,
)
from .reason import Reason, ReasonOrStr
from .reason_aws_single_sign_on_aws_sso_identity_store_api import (
    ReasonAwsSingleSignOnAwsSsoIdentityStoreApi,
    ReasonAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
)
from .reason_kms_invalid_key_usage_exception import (
    ReasonKmsInvalidKeyUsageException,
    ReasonKmsInvalidKeyUsageExceptionOrStr,
)
from .reason_kms_not_found_exception import ReasonKmsNotFoundException, ReasonKmsNotFoundExceptionOrStr
from .reason_kms_not_found_exception_aws_single_sign_on_operations_api import (
    ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApi,
    ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr,
)
from .reason_kms_not_found_exception_without_kms_invalid_key_usage_exception import (
    ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageException,
    ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr,
)
from .reason_kms_throttling_exception import ReasonKmsThrottlingException, ReasonKmsThrottlingExceptionOrStr
from .reason_kmsaccessdenied import ReasonKmsaccessdenied, ReasonKmsaccessdeniedOrStr
from .reason_kmsinvalidarn import ReasonKmsinvalidarn, ReasonKmsinvalidarnOrStr
from .reason_kmskeynotfound import ReasonKmskeynotfound, ReasonKmskeynotfoundOrStr
from .reason_kmsthrottling import ReasonKmsthrottling, ReasonKmsthrottlingOrStr
from .reason_uniquenessconstraintviolation import (
    ReasonUniquenessconstraintviolation,
    ReasonUniquenessconstraintviolationOrStr,
)
from .reason_variant_xztcaq import ReasonVariantXztcaq, ReasonVariantXztcaqOrStr
from .region_scope import RegionScope, RegionScopeOrStr
from .resource_type import ResourceType, ResourceTypeOrStr
from .status import Status, StatusOrStr
from .status_aws_single_sign_on_aws_single_sign_on_admin_api import (
    StatusAwsSingleSignOnAwsSingleSignOnAdminApi,
    StatusAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
)
from .status_aws_single_sign_on_instance_api import (
    StatusAwsSingleSignOnInstanceApi,
    StatusAwsSingleSignOnInstanceApiOrStr,
)
from .status_aws_single_sign_on_region_api import StatusAwsSingleSignOnRegionApi, StatusAwsSingleSignOnRegionApiOrStr
from .status_describe_instance_access_control_attribute_configuration_response import (
    StatusDescribeInstanceAccessControlAttributeConfigurationResponse,
    StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr,
)
from .status_describe_region_response import StatusDescribeRegionResponse, StatusDescribeRegionResponseOrStr
from .status_instance_metadata import StatusInstanceMetadata, StatusInstanceMetadataOrStr
from .status_operation_status_filter import StatusOperationStatusFilter, StatusOperationStatusFilterOrStr
from .status_region_metadata import StatusRegionMetadata, StatusRegionMetadataOrStr
from .status_remove_region_response import StatusRemoveRegionResponse, StatusRemoveRegionResponseOrStr
from .status_variant_ehrwnr import StatusVariantEhrwnr, StatusVariantEhrwnrOrStr
from .target_type import TargetType, TargetTypeOrStr
from .target_type_provision_permission_set_request import (
    TargetTypeProvisionPermissionSetRequest,
    TargetTypeProvisionPermissionSetRequestOrStr,
)
from .trusted_token_issuer_type import TrustedTokenIssuerType, TrustedTokenIssuerTypeOrStr
from .trusted_token_issuer_type_trusted_token_issuer_metadata import (
    TrustedTokenIssuerTypeTrustedTokenIssuerMetadata,
    TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr,
)
from .user_background_session_application_status import (
    UserBackgroundSessionApplicationStatus,
    UserBackgroundSessionApplicationStatusOrStr,
)
from .user_status import UserStatus, UserStatusOrStr
from .visibility import Visibility, VisibilityOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_attach_managed_policy_to_permission_set import (
    XAmzTargetAttachManagedPolicyToPermissionSet,
    XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
)
from .x_amz_target_aws_single_sign_on_application_api import (
    XAmzTargetAwsSingleSignOnApplicationApi,
    XAmzTargetAwsSingleSignOnApplicationApiOrStr,
)
from .x_amz_target_aws_single_sign_on_application_assignment_api import (
    XAmzTargetAwsSingleSignOnApplicationAssignmentApi,
    XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr,
)
from .x_amz_target_aws_single_sign_on_application_authentication_method_api import (
    XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi,
    XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr,
)
from .x_amz_target_aws_single_sign_on_application_grant_api import (
    XAmzTargetAwsSingleSignOnApplicationGrantApi,
    XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr,
)
from .x_amz_target_aws_single_sign_on_aws_single_sign_on_admin_api import (
    XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi,
    XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
)
from .x_amz_target_aws_single_sign_on_aws_sso_identity_store_api import (
    XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi,
    XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr,
)
from .x_amz_target_aws_single_sign_on_identity_store_api import (
    XAmzTargetAwsSingleSignOnIdentityStoreApi,
    XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr,
)
from .x_amz_target_aws_single_sign_on_instance_api import (
    XAmzTargetAwsSingleSignOnInstanceApi,
    XAmzTargetAwsSingleSignOnInstanceApiOrStr,
)
from .x_amz_target_aws_single_sign_on_region_api import (
    XAmzTargetAwsSingleSignOnRegionApi,
    XAmzTargetAwsSingleSignOnRegionApiOrStr,
)
from .x_amz_target_aws_single_sign_on_trusted_token_issuer_api import (
    XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi,
    XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr,
)
from .x_amz_target_create_account_assignment import (
    XAmzTargetCreateAccountAssignment,
    XAmzTargetCreateAccountAssignmentOrStr,
)
from .x_amz_target_create_group import XAmzTargetCreateGroup, XAmzTargetCreateGroupOrStr
from .x_amz_target_create_group_membership import XAmzTargetCreateGroupMembership, XAmzTargetCreateGroupMembershipOrStr
from .x_amz_target_create_instance_access_control_attribute_configuration import (
    XAmzTargetCreateInstanceAccessControlAttributeConfiguration,
    XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
)
from .x_amz_target_create_permission_set import XAmzTargetCreatePermissionSet, XAmzTargetCreatePermissionSetOrStr
from .x_amz_target_create_user import XAmzTargetCreateUser, XAmzTargetCreateUserOrStr
from .x_amz_target_delete_account_assignment import (
    XAmzTargetDeleteAccountAssignment,
    XAmzTargetDeleteAccountAssignmentOrStr,
)
from .x_amz_target_delete_application import XAmzTargetDeleteApplication, XAmzTargetDeleteApplicationOrStr
from .x_amz_target_delete_application_access_scope import (
    XAmzTargetDeleteApplicationAccessScope,
    XAmzTargetDeleteApplicationAccessScopeOrStr,
)
from .x_amz_target_delete_application_assignment import (
    XAmzTargetDeleteApplicationAssignment,
    XAmzTargetDeleteApplicationAssignmentOrStr,
)
from .x_amz_target_delete_application_authentication_method import (
    XAmzTargetDeleteApplicationAuthenticationMethod,
    XAmzTargetDeleteApplicationAuthenticationMethodOrStr,
)
from .x_amz_target_delete_application_grant import (
    XAmzTargetDeleteApplicationGrant,
    XAmzTargetDeleteApplicationGrantOrStr,
)
from .x_amz_target_delete_group import XAmzTargetDeleteGroup, XAmzTargetDeleteGroupOrStr
from .x_amz_target_delete_group_membership import XAmzTargetDeleteGroupMembership, XAmzTargetDeleteGroupMembershipOrStr
from .x_amz_target_delete_inline_policy_from_permission_set import (
    XAmzTargetDeleteInlinePolicyFromPermissionSet,
    XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
)
from .x_amz_target_delete_instance import XAmzTargetDeleteInstance, XAmzTargetDeleteInstanceOrStr
from .x_amz_target_delete_instance_access_control_attribute_configuration import (
    XAmzTargetDeleteInstanceAccessControlAttributeConfiguration,
    XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
)
from .x_amz_target_delete_permission_set import XAmzTargetDeletePermissionSet, XAmzTargetDeletePermissionSetOrStr
from .x_amz_target_delete_permissions_boundary_from_permission_set import (
    XAmzTargetDeletePermissionsBoundaryFromPermissionSet,
    XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
)
from .x_amz_target_delete_trusted_token_issuer import (
    XAmzTargetDeleteTrustedTokenIssuer,
    XAmzTargetDeleteTrustedTokenIssuerOrStr,
)
from .x_amz_target_delete_user import XAmzTargetDeleteUser, XAmzTargetDeleteUserOrStr
from .x_amz_target_describe_account_assignment_creation_status import (
    XAmzTargetDescribeAccountAssignmentCreationStatus,
    XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
)
from .x_amz_target_describe_account_assignment_deletion_status import (
    XAmzTargetDescribeAccountAssignmentDeletionStatus,
    XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
)
from .x_amz_target_describe_application import XAmzTargetDescribeApplication, XAmzTargetDescribeApplicationOrStr
from .x_amz_target_describe_application_assignment import (
    XAmzTargetDescribeApplicationAssignment,
    XAmzTargetDescribeApplicationAssignmentOrStr,
)
from .x_amz_target_describe_application_provider import (
    XAmzTargetDescribeApplicationProvider,
    XAmzTargetDescribeApplicationProviderOrStr,
)
from .x_amz_target_describe_group import XAmzTargetDescribeGroup, XAmzTargetDescribeGroupOrStr
from .x_amz_target_describe_group_membership import (
    XAmzTargetDescribeGroupMembership,
    XAmzTargetDescribeGroupMembershipOrStr,
)
from .x_amz_target_describe_instance import XAmzTargetDescribeInstance, XAmzTargetDescribeInstanceOrStr
from .x_amz_target_describe_instance_access_control_attribute_configuration import (
    XAmzTargetDescribeInstanceAccessControlAttributeConfiguration,
    XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
)
from .x_amz_target_describe_permission_set import XAmzTargetDescribePermissionSet, XAmzTargetDescribePermissionSetOrStr
from .x_amz_target_describe_permission_set_provisioning_status import (
    XAmzTargetDescribePermissionSetProvisioningStatus,
    XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
)
from .x_amz_target_describe_region import XAmzTargetDescribeRegion, XAmzTargetDescribeRegionOrStr
from .x_amz_target_describe_trusted_token_issuer import (
    XAmzTargetDescribeTrustedTokenIssuer,
    XAmzTargetDescribeTrustedTokenIssuerOrStr,
)
from .x_amz_target_describe_user import XAmzTargetDescribeUser, XAmzTargetDescribeUserOrStr
from .x_amz_target_detach_customer_managed_policy_reference_from_permission_set import (
    XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet,
    XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
)
from .x_amz_target_detach_managed_policy_from_permission_set import (
    XAmzTargetDetachManagedPolicyFromPermissionSet,
    XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
)
from .x_amz_target_get_application_access_scope import (
    XAmzTargetGetApplicationAccessScope,
    XAmzTargetGetApplicationAccessScopeOrStr,
)
from .x_amz_target_get_application_assignment_configuration import (
    XAmzTargetGetApplicationAssignmentConfiguration,
    XAmzTargetGetApplicationAssignmentConfigurationOrStr,
)
from .x_amz_target_get_application_authentication_method import (
    XAmzTargetGetApplicationAuthenticationMethod,
    XAmzTargetGetApplicationAuthenticationMethodOrStr,
)
from .x_amz_target_get_application_grant import XAmzTargetGetApplicationGrant, XAmzTargetGetApplicationGrantOrStr
from .x_amz_target_get_application_session_configuration import (
    XAmzTargetGetApplicationSessionConfiguration,
    XAmzTargetGetApplicationSessionConfigurationOrStr,
)
from .x_amz_target_get_group_id import XAmzTargetGetGroupId, XAmzTargetGetGroupIdOrStr
from .x_amz_target_get_group_membership_id import XAmzTargetGetGroupMembershipId, XAmzTargetGetGroupMembershipIdOrStr
from .x_amz_target_get_inline_policy_for_permission_set import (
    XAmzTargetGetInlinePolicyForPermissionSet,
    XAmzTargetGetInlinePolicyForPermissionSetOrStr,
)
from .x_amz_target_get_permissions_boundary_for_permission_set import (
    XAmzTargetGetPermissionsBoundaryForPermissionSet,
    XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
)
from .x_amz_target_get_user_id import XAmzTargetGetUserId, XAmzTargetGetUserIdOrStr
from .x_amz_target_is_member_in_groups import XAmzTargetIsMemberInGroups, XAmzTargetIsMemberInGroupsOrStr
from .x_amz_target_list_account_assignment_creation_status import (
    XAmzTargetListAccountAssignmentCreationStatus,
    XAmzTargetListAccountAssignmentCreationStatusOrStr,
)
from .x_amz_target_list_account_assignment_deletion_status import (
    XAmzTargetListAccountAssignmentDeletionStatus,
    XAmzTargetListAccountAssignmentDeletionStatusOrStr,
)
from .x_amz_target_list_account_assignments import (
    XAmzTargetListAccountAssignments,
    XAmzTargetListAccountAssignmentsOrStr,
)
from .x_amz_target_list_account_assignments_for_principal import (
    XAmzTargetListAccountAssignmentsForPrincipal,
    XAmzTargetListAccountAssignmentsForPrincipalOrStr,
)
from .x_amz_target_list_accounts_for_provisioned_permission_set import (
    XAmzTargetListAccountsForProvisionedPermissionSet,
    XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
)
from .x_amz_target_list_application_access_scopes import (
    XAmzTargetListApplicationAccessScopes,
    XAmzTargetListApplicationAccessScopesOrStr,
)
from .x_amz_target_list_application_assignments import (
    XAmzTargetListApplicationAssignments,
    XAmzTargetListApplicationAssignmentsOrStr,
)
from .x_amz_target_list_application_assignments_for_principal import (
    XAmzTargetListApplicationAssignmentsForPrincipal,
    XAmzTargetListApplicationAssignmentsForPrincipalOrStr,
)
from .x_amz_target_list_application_authentication_methods import (
    XAmzTargetListApplicationAuthenticationMethods,
    XAmzTargetListApplicationAuthenticationMethodsOrStr,
)
from .x_amz_target_list_application_grants import XAmzTargetListApplicationGrants, XAmzTargetListApplicationGrantsOrStr
from .x_amz_target_list_application_providers import (
    XAmzTargetListApplicationProviders,
    XAmzTargetListApplicationProvidersOrStr,
)
from .x_amz_target_list_applications import XAmzTargetListApplications, XAmzTargetListApplicationsOrStr
from .x_amz_target_list_customer_managed_policy_references_in_permission_set import (
    XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet,
    XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
)
from .x_amz_target_list_group_memberships import XAmzTargetListGroupMemberships, XAmzTargetListGroupMembershipsOrStr
from .x_amz_target_list_group_memberships_for_member import (
    XAmzTargetListGroupMembershipsForMember,
    XAmzTargetListGroupMembershipsForMemberOrStr,
)
from .x_amz_target_list_groups import XAmzTargetListGroups, XAmzTargetListGroupsOrStr
from .x_amz_target_list_identity_stores import XAmzTargetListIdentityStores, XAmzTargetListIdentityStoresOrStr
from .x_amz_target_list_instances import XAmzTargetListInstances, XAmzTargetListInstancesOrStr
from .x_amz_target_list_managed_policies_in_permission_set import (
    XAmzTargetListManagedPoliciesInPermissionSet,
    XAmzTargetListManagedPoliciesInPermissionSetOrStr,
)
from .x_amz_target_list_permission_set_provisioning_status import (
    XAmzTargetListPermissionSetProvisioningStatus,
    XAmzTargetListPermissionSetProvisioningStatusOrStr,
)
from .x_amz_target_list_permission_sets import XAmzTargetListPermissionSets, XAmzTargetListPermissionSetsOrStr
from .x_amz_target_list_permission_sets_provisioned_to_account import (
    XAmzTargetListPermissionSetsProvisionedToAccount,
    XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
)
from .x_amz_target_list_regions import XAmzTargetListRegions, XAmzTargetListRegionsOrStr
from .x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResource, XAmzTargetListTagsForResourceOrStr
from .x_amz_target_list_trusted_token_issuers import (
    XAmzTargetListTrustedTokenIssuers,
    XAmzTargetListTrustedTokenIssuersOrStr,
)
from .x_amz_target_list_users import XAmzTargetListUsers, XAmzTargetListUsersOrStr
from .x_amz_target_provision_permission_set import (
    XAmzTargetProvisionPermissionSet,
    XAmzTargetProvisionPermissionSetOrStr,
)
from .x_amz_target_put_application_assignment_configuration import (
    XAmzTargetPutApplicationAssignmentConfiguration,
    XAmzTargetPutApplicationAssignmentConfigurationOrStr,
)
from .x_amz_target_put_application_session_configuration import (
    XAmzTargetPutApplicationSessionConfiguration,
    XAmzTargetPutApplicationSessionConfigurationOrStr,
)
from .x_amz_target_put_inline_policy_to_permission_set import (
    XAmzTargetPutInlinePolicyToPermissionSet,
    XAmzTargetPutInlinePolicyToPermissionSetOrStr,
)
from .x_amz_target_put_permissions_boundary_to_permission_set import (
    XAmzTargetPutPermissionsBoundaryToPermissionSet,
    XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
)
from .x_amz_target_remove_region import XAmzTargetRemoveRegion, XAmzTargetRemoveRegionOrStr
from .x_amz_target_tag_resource import XAmzTargetTagResource, XAmzTargetTagResourceOrStr
from .x_amz_target_untag_resource import XAmzTargetUntagResource, XAmzTargetUntagResourceOrStr
from .x_amz_target_update_application import XAmzTargetUpdateApplication, XAmzTargetUpdateApplicationOrStr
from .x_amz_target_update_group import XAmzTargetUpdateGroup, XAmzTargetUpdateGroupOrStr
from .x_amz_target_update_identity_store import XAmzTargetUpdateIdentityStore, XAmzTargetUpdateIdentityStoreOrStr
from .x_amz_target_update_instance import XAmzTargetUpdateInstance, XAmzTargetUpdateInstanceOrStr
from .x_amz_target_update_instance_access_control_attribute_configuration import (
    XAmzTargetUpdateInstanceAccessControlAttributeConfiguration,
    XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
)
from .x_amz_target_update_permission_set import XAmzTargetUpdatePermissionSet, XAmzTargetUpdatePermissionSetOrStr
from .x_amz_target_update_trusted_token_issuer import (
    XAmzTargetUpdateTrustedTokenIssuer,
    XAmzTargetUpdateTrustedTokenIssuerOrStr,
)
from .x_amz_target_update_user import XAmzTargetUpdateUser, XAmzTargetUpdateUserOrStr

__all__ = [
    "AuthenticationMethodType",
    "AuthenticationMethodTypeOrStr",
    "EncryptionStatus",
    "EncryptionStatusOrStr",
    "FederationProtocol",
    "FederationProtocolDescribeApplicationProviderResponse",
    "FederationProtocolDescribeApplicationProviderResponseOrStr",
    "FederationProtocolOrStr",
    "GrantType",
    "GrantTypeGetApplicationGrantRequest",
    "GrantTypeGetApplicationGrantRequestOrStr",
    "GrantTypeGrantItem",
    "GrantTypeGrantItemOrStr",
    "GrantTypeOrStr",
    "GrantTypePutApplicationGrantRequest",
    "GrantTypePutApplicationGrantRequestOrStr",
    "JwksRetrievalOption",
    "JwksRetrievalOptionOrStr",
    "KeyType",
    "KeyTypeOrStr",
    "Origin",
    "OriginOrStr",
    "PrincipalType",
    "PrincipalTypeAwsSingleSignOnOperationsApi",
    "PrincipalTypeAwsSingleSignOnOperationsApiOrStr",
    "PrincipalTypeDeleteAccountAssignmentRequest",
    "PrincipalTypeDeleteAccountAssignmentRequestOrStr",
    "PrincipalTypeDeleteApplicationAssignmentRequest",
    "PrincipalTypeDeleteApplicationAssignmentRequestOrStr",
    "PrincipalTypeListAccountAssignmentsForPrincipalRequest",
    "PrincipalTypeListAccountAssignmentsForPrincipalRequestOrStr",
    "PrincipalTypeListApplicationAssignmentsForPrincipalRequest",
    "PrincipalTypeListApplicationAssignmentsForPrincipalRequestOrStr",
    "PrincipalTypeOrStr",
    "PrincipalTypeVariantKbcdsz",
    "PrincipalTypeVariantKbcdszOrStr",
    "ProvisioningStatus",
    "ProvisioningStatusListPermissionSetsProvisionedToAccountRequest",
    "ProvisioningStatusListPermissionSetsProvisionedToAccountRequestOrStr",
    "ProvisioningStatusOrStr",
    "Reason",
    "ReasonAwsSingleSignOnAwsSsoIdentityStoreApi",
    "ReasonAwsSingleSignOnAwsSsoIdentityStoreApiOrStr",
    "ReasonKmsInvalidKeyUsageException",
    "ReasonKmsInvalidKeyUsageExceptionOrStr",
    "ReasonKmsNotFoundException",
    "ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApi",
    "ReasonKmsNotFoundExceptionAwsSingleSignOnOperationsApiOrStr",
    "ReasonKmsNotFoundExceptionOrStr",
    "ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageException",
    "ReasonKmsNotFoundExceptionWithoutKmsInvalidKeyUsageExceptionOrStr",
    "ReasonKmsThrottlingException",
    "ReasonKmsThrottlingExceptionOrStr",
    "ReasonKmsaccessdenied",
    "ReasonKmsaccessdeniedOrStr",
    "ReasonKmsinvalidarn",
    "ReasonKmsinvalidarnOrStr",
    "ReasonKmskeynotfound",
    "ReasonKmskeynotfoundOrStr",
    "ReasonKmsthrottling",
    "ReasonKmsthrottlingOrStr",
    "ReasonOrStr",
    "ReasonUniquenessconstraintviolation",
    "ReasonUniquenessconstraintviolationOrStr",
    "ReasonVariantXztcaq",
    "ReasonVariantXztcaqOrStr",
    "RegionScope",
    "RegionScopeOrStr",
    "ResourceType",
    "ResourceTypeOrStr",
    "Status",
    "StatusAwsSingleSignOnAwsSingleSignOnAdminApi",
    "StatusAwsSingleSignOnAwsSingleSignOnAdminApiOrStr",
    "StatusAwsSingleSignOnInstanceApi",
    "StatusAwsSingleSignOnInstanceApiOrStr",
    "StatusAwsSingleSignOnRegionApi",
    "StatusAwsSingleSignOnRegionApiOrStr",
    "StatusDescribeInstanceAccessControlAttributeConfigurationResponse",
    "StatusDescribeInstanceAccessControlAttributeConfigurationResponseOrStr",
    "StatusDescribeRegionResponse",
    "StatusDescribeRegionResponseOrStr",
    "StatusInstanceMetadata",
    "StatusInstanceMetadataOrStr",
    "StatusOperationStatusFilter",
    "StatusOperationStatusFilterOrStr",
    "StatusOrStr",
    "StatusRegionMetadata",
    "StatusRegionMetadataOrStr",
    "StatusRemoveRegionResponse",
    "StatusRemoveRegionResponseOrStr",
    "StatusVariantEhrwnr",
    "StatusVariantEhrwnrOrStr",
    "TargetType",
    "TargetTypeOrStr",
    "TargetTypeProvisionPermissionSetRequest",
    "TargetTypeProvisionPermissionSetRequestOrStr",
    "TrustedTokenIssuerType",
    "TrustedTokenIssuerTypeOrStr",
    "TrustedTokenIssuerTypeTrustedTokenIssuerMetadata",
    "TrustedTokenIssuerTypeTrustedTokenIssuerMetadataOrStr",
    "UserBackgroundSessionApplicationStatus",
    "UserBackgroundSessionApplicationStatusOrStr",
    "UserStatus",
    "UserStatusOrStr",
    "Visibility",
    "VisibilityOrStr",
    "XAmzTarget",
    "XAmzTargetAttachManagedPolicyToPermissionSet",
    "XAmzTargetAttachManagedPolicyToPermissionSetOrStr",
    "XAmzTargetAwsSingleSignOnApplicationApi",
    "XAmzTargetAwsSingleSignOnApplicationApiOrStr",
    "XAmzTargetAwsSingleSignOnApplicationAssignmentApi",
    "XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr",
    "XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi",
    "XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr",
    "XAmzTargetAwsSingleSignOnApplicationGrantApi",
    "XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr",
    "XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi",
    "XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr",
    "XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi",
    "XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr",
    "XAmzTargetAwsSingleSignOnIdentityStoreApi",
    "XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr",
    "XAmzTargetAwsSingleSignOnInstanceApi",
    "XAmzTargetAwsSingleSignOnInstanceApiOrStr",
    "XAmzTargetAwsSingleSignOnRegionApi",
    "XAmzTargetAwsSingleSignOnRegionApiOrStr",
    "XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi",
    "XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr",
    "XAmzTargetCreateAccountAssignment",
    "XAmzTargetCreateAccountAssignmentOrStr",
    "XAmzTargetCreateGroup",
    "XAmzTargetCreateGroupMembership",
    "XAmzTargetCreateGroupMembershipOrStr",
    "XAmzTargetCreateGroupOrStr",
    "XAmzTargetCreateInstanceAccessControlAttributeConfiguration",
    "XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr",
    "XAmzTargetCreatePermissionSet",
    "XAmzTargetCreatePermissionSetOrStr",
    "XAmzTargetCreateUser",
    "XAmzTargetCreateUserOrStr",
    "XAmzTargetDeleteAccountAssignment",
    "XAmzTargetDeleteAccountAssignmentOrStr",
    "XAmzTargetDeleteApplication",
    "XAmzTargetDeleteApplicationAccessScope",
    "XAmzTargetDeleteApplicationAccessScopeOrStr",
    "XAmzTargetDeleteApplicationAssignment",
    "XAmzTargetDeleteApplicationAssignmentOrStr",
    "XAmzTargetDeleteApplicationAuthenticationMethod",
    "XAmzTargetDeleteApplicationAuthenticationMethodOrStr",
    "XAmzTargetDeleteApplicationGrant",
    "XAmzTargetDeleteApplicationGrantOrStr",
    "XAmzTargetDeleteApplicationOrStr",
    "XAmzTargetDeleteGroup",
    "XAmzTargetDeleteGroupMembership",
    "XAmzTargetDeleteGroupMembershipOrStr",
    "XAmzTargetDeleteGroupOrStr",
    "XAmzTargetDeleteInlinePolicyFromPermissionSet",
    "XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr",
    "XAmzTargetDeleteInstance",
    "XAmzTargetDeleteInstanceAccessControlAttributeConfiguration",
    "XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr",
    "XAmzTargetDeleteInstanceOrStr",
    "XAmzTargetDeletePermissionSet",
    "XAmzTargetDeletePermissionSetOrStr",
    "XAmzTargetDeletePermissionsBoundaryFromPermissionSet",
    "XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr",
    "XAmzTargetDeleteTrustedTokenIssuer",
    "XAmzTargetDeleteTrustedTokenIssuerOrStr",
    "XAmzTargetDeleteUser",
    "XAmzTargetDeleteUserOrStr",
    "XAmzTargetDescribeAccountAssignmentCreationStatus",
    "XAmzTargetDescribeAccountAssignmentCreationStatusOrStr",
    "XAmzTargetDescribeAccountAssignmentDeletionStatus",
    "XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr",
    "XAmzTargetDescribeApplication",
    "XAmzTargetDescribeApplicationAssignment",
    "XAmzTargetDescribeApplicationAssignmentOrStr",
    "XAmzTargetDescribeApplicationOrStr",
    "XAmzTargetDescribeApplicationProvider",
    "XAmzTargetDescribeApplicationProviderOrStr",
    "XAmzTargetDescribeGroup",
    "XAmzTargetDescribeGroupMembership",
    "XAmzTargetDescribeGroupMembershipOrStr",
    "XAmzTargetDescribeGroupOrStr",
    "XAmzTargetDescribeInstance",
    "XAmzTargetDescribeInstanceAccessControlAttributeConfiguration",
    "XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr",
    "XAmzTargetDescribeInstanceOrStr",
    "XAmzTargetDescribePermissionSet",
    "XAmzTargetDescribePermissionSetOrStr",
    "XAmzTargetDescribePermissionSetProvisioningStatus",
    "XAmzTargetDescribePermissionSetProvisioningStatusOrStr",
    "XAmzTargetDescribeRegion",
    "XAmzTargetDescribeRegionOrStr",
    "XAmzTargetDescribeTrustedTokenIssuer",
    "XAmzTargetDescribeTrustedTokenIssuerOrStr",
    "XAmzTargetDescribeUser",
    "XAmzTargetDescribeUserOrStr",
    "XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet",
    "XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr",
    "XAmzTargetDetachManagedPolicyFromPermissionSet",
    "XAmzTargetDetachManagedPolicyFromPermissionSetOrStr",
    "XAmzTargetGetApplicationAccessScope",
    "XAmzTargetGetApplicationAccessScopeOrStr",
    "XAmzTargetGetApplicationAssignmentConfiguration",
    "XAmzTargetGetApplicationAssignmentConfigurationOrStr",
    "XAmzTargetGetApplicationAuthenticationMethod",
    "XAmzTargetGetApplicationAuthenticationMethodOrStr",
    "XAmzTargetGetApplicationGrant",
    "XAmzTargetGetApplicationGrantOrStr",
    "XAmzTargetGetApplicationSessionConfiguration",
    "XAmzTargetGetApplicationSessionConfigurationOrStr",
    "XAmzTargetGetGroupId",
    "XAmzTargetGetGroupIdOrStr",
    "XAmzTargetGetGroupMembershipId",
    "XAmzTargetGetGroupMembershipIdOrStr",
    "XAmzTargetGetInlinePolicyForPermissionSet",
    "XAmzTargetGetInlinePolicyForPermissionSetOrStr",
    "XAmzTargetGetPermissionsBoundaryForPermissionSet",
    "XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr",
    "XAmzTargetGetUserId",
    "XAmzTargetGetUserIdOrStr",
    "XAmzTargetIsMemberInGroups",
    "XAmzTargetIsMemberInGroupsOrStr",
    "XAmzTargetListAccountAssignmentCreationStatus",
    "XAmzTargetListAccountAssignmentCreationStatusOrStr",
    "XAmzTargetListAccountAssignmentDeletionStatus",
    "XAmzTargetListAccountAssignmentDeletionStatusOrStr",
    "XAmzTargetListAccountAssignments",
    "XAmzTargetListAccountAssignmentsForPrincipal",
    "XAmzTargetListAccountAssignmentsForPrincipalOrStr",
    "XAmzTargetListAccountAssignmentsOrStr",
    "XAmzTargetListAccountsForProvisionedPermissionSet",
    "XAmzTargetListAccountsForProvisionedPermissionSetOrStr",
    "XAmzTargetListApplicationAccessScopes",
    "XAmzTargetListApplicationAccessScopesOrStr",
    "XAmzTargetListApplicationAssignments",
    "XAmzTargetListApplicationAssignmentsForPrincipal",
    "XAmzTargetListApplicationAssignmentsForPrincipalOrStr",
    "XAmzTargetListApplicationAssignmentsOrStr",
    "XAmzTargetListApplicationAuthenticationMethods",
    "XAmzTargetListApplicationAuthenticationMethodsOrStr",
    "XAmzTargetListApplicationGrants",
    "XAmzTargetListApplicationGrantsOrStr",
    "XAmzTargetListApplicationProviders",
    "XAmzTargetListApplicationProvidersOrStr",
    "XAmzTargetListApplications",
    "XAmzTargetListApplicationsOrStr",
    "XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet",
    "XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr",
    "XAmzTargetListGroupMemberships",
    "XAmzTargetListGroupMembershipsForMember",
    "XAmzTargetListGroupMembershipsForMemberOrStr",
    "XAmzTargetListGroupMembershipsOrStr",
    "XAmzTargetListGroups",
    "XAmzTargetListGroupsOrStr",
    "XAmzTargetListIdentityStores",
    "XAmzTargetListIdentityStoresOrStr",
    "XAmzTargetListInstances",
    "XAmzTargetListInstancesOrStr",
    "XAmzTargetListManagedPoliciesInPermissionSet",
    "XAmzTargetListManagedPoliciesInPermissionSetOrStr",
    "XAmzTargetListPermissionSetProvisioningStatus",
    "XAmzTargetListPermissionSetProvisioningStatusOrStr",
    "XAmzTargetListPermissionSets",
    "XAmzTargetListPermissionSetsOrStr",
    "XAmzTargetListPermissionSetsProvisionedToAccount",
    "XAmzTargetListPermissionSetsProvisionedToAccountOrStr",
    "XAmzTargetListRegions",
    "XAmzTargetListRegionsOrStr",
    "XAmzTargetListTagsForResource",
    "XAmzTargetListTagsForResourceOrStr",
    "XAmzTargetListTrustedTokenIssuers",
    "XAmzTargetListTrustedTokenIssuersOrStr",
    "XAmzTargetListUsers",
    "XAmzTargetListUsersOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetProvisionPermissionSet",
    "XAmzTargetProvisionPermissionSetOrStr",
    "XAmzTargetPutApplicationAssignmentConfiguration",
    "XAmzTargetPutApplicationAssignmentConfigurationOrStr",
    "XAmzTargetPutApplicationSessionConfiguration",
    "XAmzTargetPutApplicationSessionConfigurationOrStr",
    "XAmzTargetPutInlinePolicyToPermissionSet",
    "XAmzTargetPutInlinePolicyToPermissionSetOrStr",
    "XAmzTargetPutPermissionsBoundaryToPermissionSet",
    "XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr",
    "XAmzTargetRemoveRegion",
    "XAmzTargetRemoveRegionOrStr",
    "XAmzTargetTagResource",
    "XAmzTargetTagResourceOrStr",
    "XAmzTargetUntagResource",
    "XAmzTargetUntagResourceOrStr",
    "XAmzTargetUpdateApplication",
    "XAmzTargetUpdateApplicationOrStr",
    "XAmzTargetUpdateGroup",
    "XAmzTargetUpdateGroupOrStr",
    "XAmzTargetUpdateIdentityStore",
    "XAmzTargetUpdateIdentityStoreOrStr",
    "XAmzTargetUpdateInstance",
    "XAmzTargetUpdateInstanceAccessControlAttributeConfiguration",
    "XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr",
    "XAmzTargetUpdateInstanceOrStr",
    "XAmzTargetUpdatePermissionSet",
    "XAmzTargetUpdatePermissionSetOrStr",
    "XAmzTargetUpdateTrustedTokenIssuer",
    "XAmzTargetUpdateTrustedTokenIssuerOrStr",
    "XAmzTargetUpdateUser",
    "XAmzTargetUpdateUserOrStr",
]
