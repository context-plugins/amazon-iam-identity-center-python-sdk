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
from ..errors.attach_customer_managed_policy_reference_to_permission_set_error import (
    AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody,
    attach_customer_managed_policy_reference_to_permission_set_error_mapper,
)
from ..errors.attach_managed_policy_to_permission_set_error import (
    AttachManagedPolicyToPermissionSetErrorBody,
    attach_managed_policy_to_permission_set_error_mapper,
)
from ..errors.create_account_assignment_error import (
    CreateAccountAssignmentErrorBody,
    create_account_assignment_error_mapper,
)
from ..errors.create_instance_access_control_attribute_configuration_error import (
    CreateInstanceAccessControlAttributeConfigurationErrorBody,
    create_instance_access_control_attribute_configuration_error_mapper,
)
from ..errors.create_permission_set_error import CreatePermissionSetErrorBody, create_permission_set_error_mapper
from ..errors.delete_account_assignment_error import (
    DeleteAccountAssignmentErrorBody,
    delete_account_assignment_error_mapper,
)
from ..errors.delete_inline_policy_from_permission_set_error import (
    DeleteInlinePolicyFromPermissionSetErrorBody,
    delete_inline_policy_from_permission_set_error_mapper,
)
from ..errors.delete_instance_access_control_attribute_configuration_error import (
    DeleteInstanceAccessControlAttributeConfigurationErrorBody,
    delete_instance_access_control_attribute_configuration_error_mapper,
)
from ..errors.delete_permission_set_error import DeletePermissionSetErrorBody, delete_permission_set_error_mapper
from ..errors.delete_permissions_boundary_from_permission_set_error import (
    DeletePermissionsBoundaryFromPermissionSetErrorBody,
    delete_permissions_boundary_from_permission_set_error_mapper,
)
from ..errors.describe_account_assignment_creation_status_error import (
    DescribeAccountAssignmentCreationStatusErrorBody,
    describe_account_assignment_creation_status_error_mapper,
)
from ..errors.describe_account_assignment_deletion_status_error import (
    DescribeAccountAssignmentDeletionStatusErrorBody,
    describe_account_assignment_deletion_status_error_mapper,
)
from ..errors.describe_instance_access_control_attribute_configuration_error import (
    DescribeInstanceAccessControlAttributeConfigurationErrorBody,
    describe_instance_access_control_attribute_configuration_error_mapper,
)
from ..errors.describe_permission_set_error import DescribePermissionSetErrorBody, describe_permission_set_error_mapper
from ..errors.describe_permission_set_provisioning_status_error import (
    DescribePermissionSetProvisioningStatusErrorBody,
    describe_permission_set_provisioning_status_error_mapper,
)
from ..errors.detach_customer_managed_policy_reference_from_permission_set_error import (
    DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody,
    detach_customer_managed_policy_reference_from_permission_set_error_mapper,
)
from ..errors.detach_managed_policy_from_permission_set_error import (
    DetachManagedPolicyFromPermissionSetErrorBody,
    detach_managed_policy_from_permission_set_error_mapper,
)
from ..errors.get_inline_policy_for_permission_set_error import (
    GetInlinePolicyForPermissionSetErrorBody,
    get_inline_policy_for_permission_set_error_mapper,
)
from ..errors.get_permissions_boundary_for_permission_set_error import (
    GetPermissionsBoundaryForPermissionSetErrorBody,
    get_permissions_boundary_for_permission_set_error_mapper,
)
from ..errors.list_account_assignment_creation_status_error import (
    ListAccountAssignmentCreationStatusErrorBody,
    list_account_assignment_creation_status_error_mapper,
)
from ..errors.list_account_assignment_deletion_status_error import (
    ListAccountAssignmentDeletionStatusErrorBody,
    list_account_assignment_deletion_status_error_mapper,
)
from ..errors.list_account_assignments_error import (
    ListAccountAssignmentsErrorBody,
    list_account_assignments_error_mapper,
)
from ..errors.list_accounts_for_provisioned_permission_set_error import (
    ListAccountsForProvisionedPermissionSetErrorBody,
    list_accounts_for_provisioned_permission_set_error_mapper,
)
from ..errors.list_customer_managed_policy_references_in_permission_set_error import (
    ListCustomerManagedPolicyReferencesInPermissionSetErrorBody,
    list_customer_managed_policy_references_in_permission_set_error_mapper,
)
from ..errors.list_instances_error import ListInstancesErrorBody, list_instances_error_mapper
from ..errors.list_managed_policies_in_permission_set_error import (
    ListManagedPoliciesInPermissionSetErrorBody,
    list_managed_policies_in_permission_set_error_mapper,
)
from ..errors.list_permission_set_provisioning_status_error import (
    ListPermissionSetProvisioningStatusErrorBody,
    list_permission_set_provisioning_status_error_mapper,
)
from ..errors.list_permission_sets_error import ListPermissionSetsErrorBody, list_permission_sets_error_mapper
from ..errors.list_permission_sets_provisioned_to_account_error import (
    ListPermissionSetsProvisionedToAccountErrorBody,
    list_permission_sets_provisioned_to_account_error_mapper,
)
from ..errors.list_tags_for_resource_error import ListTagsForResourceErrorBody, list_tags_for_resource_error_mapper
from ..errors.provision_permission_set_error import (
    ProvisionPermissionSetErrorBody,
    provision_permission_set_error_mapper,
)
from ..errors.put_inline_policy_to_permission_set_error import (
    PutInlinePolicyToPermissionSetErrorBody,
    put_inline_policy_to_permission_set_error_mapper,
)
from ..errors.put_permissions_boundary_to_permission_set_error import (
    PutPermissionsBoundaryToPermissionSetErrorBody,
    put_permissions_boundary_to_permission_set_error_mapper,
)
from ..errors.tag_resource_error import TagResourceErrorBody, tag_resource_error_mapper
from ..errors.untag_resource_error import UntagResourceErrorBody, untag_resource_error_mapper
from ..errors.update_instance_access_control_attribute_configuration_error import (
    UpdateInstanceAccessControlAttributeConfigurationErrorBody,
    update_instance_access_control_attribute_configuration_error_mapper,
)
from ..errors.update_permission_set_error import UpdatePermissionSetErrorBody, update_permission_set_error_mapper
from ..models.enums.x_amz_target_attach_managed_policy_to_permission_set import (
    XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
)
from ..models.enums.x_amz_target_aws_single_sign_on_aws_single_sign_on_admin_api import (
    XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
)
from ..models.enums.x_amz_target_create_account_assignment import XAmzTargetCreateAccountAssignmentOrStr
from ..models.enums.x_amz_target_create_instance_access_control_attribute_configuration import (
    XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
)
from ..models.enums.x_amz_target_create_permission_set import XAmzTargetCreatePermissionSetOrStr
from ..models.enums.x_amz_target_delete_account_assignment import XAmzTargetDeleteAccountAssignmentOrStr
from ..models.enums.x_amz_target_delete_inline_policy_from_permission_set import (
    XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
)
from ..models.enums.x_amz_target_delete_instance_access_control_attribute_configuration import (
    XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
)
from ..models.enums.x_amz_target_delete_permission_set import XAmzTargetDeletePermissionSetOrStr
from ..models.enums.x_amz_target_delete_permissions_boundary_from_permission_set import (
    XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
)
from ..models.enums.x_amz_target_describe_account_assignment_creation_status import (
    XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
)
from ..models.enums.x_amz_target_describe_account_assignment_deletion_status import (
    XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
)
from ..models.enums.x_amz_target_describe_instance_access_control_attribute_configuration import (
    XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
)
from ..models.enums.x_amz_target_describe_permission_set import XAmzTargetDescribePermissionSetOrStr
from ..models.enums.x_amz_target_describe_permission_set_provisioning_status import (
    XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
)
from ..models.enums.x_amz_target_detach_customer_managed_policy_reference_from_permission_set import (
    XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
)
from ..models.enums.x_amz_target_detach_managed_policy_from_permission_set import (
    XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
)
from ..models.enums.x_amz_target_get_inline_policy_for_permission_set import (
    XAmzTargetGetInlinePolicyForPermissionSetOrStr,
)
from ..models.enums.x_amz_target_get_permissions_boundary_for_permission_set import (
    XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
)
from ..models.enums.x_amz_target_list_account_assignment_creation_status import (
    XAmzTargetListAccountAssignmentCreationStatusOrStr,
)
from ..models.enums.x_amz_target_list_account_assignment_deletion_status import (
    XAmzTargetListAccountAssignmentDeletionStatusOrStr,
)
from ..models.enums.x_amz_target_list_account_assignments import XAmzTargetListAccountAssignmentsOrStr
from ..models.enums.x_amz_target_list_accounts_for_provisioned_permission_set import (
    XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
)
from ..models.enums.x_amz_target_list_customer_managed_policy_references_in_permission_set import (
    XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
)
from ..models.enums.x_amz_target_list_instances import XAmzTargetListInstancesOrStr
from ..models.enums.x_amz_target_list_managed_policies_in_permission_set import (
    XAmzTargetListManagedPoliciesInPermissionSetOrStr,
)
from ..models.enums.x_amz_target_list_permission_set_provisioning_status import (
    XAmzTargetListPermissionSetProvisioningStatusOrStr,
)
from ..models.enums.x_amz_target_list_permission_sets import XAmzTargetListPermissionSetsOrStr
from ..models.enums.x_amz_target_list_permission_sets_provisioned_to_account import (
    XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
)
from ..models.enums.x_amz_target_list_tags_for_resource import XAmzTargetListTagsForResourceOrStr
from ..models.enums.x_amz_target_provision_permission_set import XAmzTargetProvisionPermissionSetOrStr
from ..models.enums.x_amz_target_put_inline_policy_to_permission_set import (
    XAmzTargetPutInlinePolicyToPermissionSetOrStr,
)
from ..models.enums.x_amz_target_put_permissions_boundary_to_permission_set import (
    XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
)
from ..models.enums.x_amz_target_tag_resource import XAmzTargetTagResourceOrStr
from ..models.enums.x_amz_target_untag_resource import XAmzTargetUntagResourceOrStr
from ..models.enums.x_amz_target_update_instance_access_control_attribute_configuration import (
    XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
)
from ..models.enums.x_amz_target_update_permission_set import XAmzTargetUpdatePermissionSetOrStr
from ..server.server import Server


class AwsSingleSignOnAdmin:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = AwsSingleSignOnAdminWithRawResponse(client, server, auth)

    def attach_customer_managed_policy_reference_to_permission_set(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified customer managed policy to the specified PermissionSet.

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
            self._with_raw_response.attach_customer_managed_policy_reference_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def attach_managed_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon Web Services managed policy ARN to a permission set. If the permission set is already
        referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this
        operation. Calling ProvisionPermissionSet applies the corresponding IAM policy updates to all assigned accounts.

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
            self._with_raw_response.attach_managed_policy_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def create_account_assignment(
        self,
        x_amz_target: XAmzTargetCreateAccountAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Assigns access to a principal for a specified Amazon Web Services account using a specified permission set.
        The term principal here refers to a user or group that is defined in IAM Identity Center. As part of a
        successful CreateAccountAssignment call, the specified permission set will automatically be provisioned to the
        account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If
        the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts
        will not be updated automatically. In this case, you must call ProvisionPermissionSet to make these updates.
        After a successful response, call DescribeAccountAssignmentCreationStatus to describe the status of an
        assignment creation request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_account_assignment(x_amz_target, request_options=request_options))

    def create_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance.
        You can also specify new attributes to add to your ABAC configuration during the enabling process. For more
        information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide. After a
        successful response, call DescribeInstanceAccessControlAttributeConfiguration to validate that
        InstanceAccessControlAttributeConfiguration was created.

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
            self._with_raw_response.create_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def create_permission_set(
        self, x_amz_target: XAmzTargetCreatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a permission set within a specified IAM Identity Center instance. To grant users and groups access to
        Amazon Web Services account resources, use CreateAccountAssignment .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_permission_set(x_amz_target, request_options=request_options))

    def delete_account_assignment(
        self,
        x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a principal's access from a specified Amazon Web Services account using a specified permission set.
        After a successful response, call DescribeAccountAssignmentDeletionStatus to describe the status of an
        assignment deletion request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_account_assignment(x_amz_target, request_options=request_options))

    def delete_inline_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the inline policy from a specified permission set.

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
            self._with_raw_response.delete_inline_policy_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance
        and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are
        received from an identity source and any custom attributes you have previously configured will not be passed.
        For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            self._with_raw_response.delete_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def delete_permission_set(
        self, x_amz_target: XAmzTargetDeletePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Deletes the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_permission_set(x_amz_target, request_options=request_options))

    def delete_permissions_boundary_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary from a specified PermissionSet.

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
            self._with_raw_response.delete_permissions_boundary_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the assignment creation request.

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
            self._with_raw_response.describe_account_assignment_creation_status(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the assignment deletion request.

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
            self._with_raw_response.describe_account_assignment_deletion_status(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of IAM Identity Center identity store attributes that have been configured to work with
        attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return
        attributes configured and sent by an external identity provider. For more information about ABAC, see
        Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            self._with_raw_response.describe_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def describe_permission_set(
        self, x_amz_target: XAmzTargetDescribePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Gets the details of the permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_permission_set(x_amz_target, request_options=request_options))

    def describe_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status for the given permission set provisioning request.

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
            self._with_raw_response.describe_permission_set_provisioning_status(
                x_amz_target, request_options=request_options
            ),
        )

    def detach_customer_managed_policy_reference_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified customer managed policy from the specified PermissionSet.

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
            self._with_raw_response.detach_customer_managed_policy_reference_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def detach_managed_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.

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
            self._with_raw_response.detach_managed_policy_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def get_inline_policy_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains the inline policy assigned to the permission set.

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
            self._with_raw_response.get_inline_policy_for_permission_set(x_amz_target, request_options=request_options)
        )

    def get_permissions_boundary_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains the permissions boundary for a specified PermissionSet.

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
            self._with_raw_response.get_permissions_boundary_for_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def list_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity
        Center instance.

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
            self._with_raw_response.list_account_assignment_creation_status(
                x_amz_target, request_options=request_options
            ),
        )

    def list_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity
        Center instance.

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
            self._with_raw_response.list_account_assignment_deletion_status(
                x_amz_target, request_options=request_options
            ),
        )

    def list_account_assignments(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the assignee of the specified Amazon Web Services account with the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_account_assignments(x_amz_target, request_options=request_options))

    def list_accounts_for_provisioned_permission_set(
        self,
        x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the Amazon Web Services accounts where the specified permission set is provisioned.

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
            self._with_raw_response.list_accounts_for_provisioned_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def list_customer_managed_policy_references_in_permission_set(
        self,
        x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all customer managed policies attached to a specified PermissionSet.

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
            self._with_raw_response.list_customer_managed_policy_references_in_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    def list_managed_policies_in_permission_set(
        self,
        x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the Amazon Web Services managed policy that is attached to a specified permission set.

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
            self._with_raw_response.list_managed_policies_in_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def list_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.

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
            self._with_raw_response.list_permission_set_provisioning_status(
                x_amz_target, request_options=request_options
            ),
        )

    def list_permission_sets(
        self, x_amz_target: XAmzTargetListPermissionSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the PermissionSets in an IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_permission_sets(x_amz_target, request_options=request_options))

    def list_permission_sets_provisioned_to_account(
        self,
        x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the permission sets that are provisioned to a specified Amazon Web Services account.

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
            self._with_raw_response.list_permission_sets_provisioned_to_account(
                x_amz_target, request_options=request_options
            ),
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Lists the tags that are attached to a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options))

    def provision_permission_set(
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
        return unwrap(self._with_raw_response.provision_permission_set(x_amz_target, request_options=request_options))

    def put_inline_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an inline policy to a permission set. If the permission set is already referenced by one or more
        account assignments, you will need to call ProvisionPermissionSet after this action to apply the corresponding
        IAM policy updates to all assigned accounts.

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
            self._with_raw_response.put_inline_policy_to_permission_set(x_amz_target, request_options=request_options)
        )

    def put_permissions_boundary_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a
        permissions boundary.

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
            self._with_raw_response.put_permissions_boundary_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Associates a set of tags with a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates a set of tags from a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    def update_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center
        instance for attributes-based access control (ABAC). When using an external identity provider as an identity
        source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the
        IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center
        replaces the attribute value with the value from the IAM Identity Center identity store. For more information
        about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            self._with_raw_response.update_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    def update_permission_set(
        self, x_amz_target: XAmzTargetUpdatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Updates an existing permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.update_permission_set(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AwsSingleSignOnAdminWithRawResponse:
        return self._with_raw_response


class AsyncAwsSingleSignOnAdmin:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncAwsSingleSignOnAdminWithRawResponse(client, server, auth)

    async def attach_customer_managed_policy_reference_to_permission_set(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches the specified customer managed policy to the specified PermissionSet.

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
            await self._with_raw_response.attach_customer_managed_policy_reference_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def attach_managed_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon Web Services managed policy ARN to a permission set. If the permission set is already
        referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this
        operation. Calling ProvisionPermissionSet applies the corresponding IAM policy updates to all assigned accounts.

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
            await self._with_raw_response.attach_managed_policy_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_account_assignment(
        self,
        x_amz_target: XAmzTargetCreateAccountAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Assigns access to a principal for a specified Amazon Web Services account using a specified permission set.
        The term principal here refers to a user or group that is defined in IAM Identity Center. As part of a
        successful CreateAccountAssignment call, the specified permission set will automatically be provisioned to the
        account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If
        the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts
        will not be updated automatically. In this case, you must call ProvisionPermissionSet to make these updates.
        After a successful response, call DescribeAccountAssignmentCreationStatus to describe the status of an
        assignment creation request.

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
            await self._with_raw_response.create_account_assignment(x_amz_target, request_options=request_options)
        )

    async def create_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance.
        You can also specify new attributes to add to your ABAC configuration during the enabling process. For more
        information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide. After a
        successful response, call DescribeInstanceAccessControlAttributeConfiguration to validate that
        InstanceAccessControlAttributeConfiguration was created.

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
            await self._with_raw_response.create_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def create_permission_set(
        self,
        x_amz_target: XAmzTargetCreatePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a permission set within a specified IAM Identity Center instance. To grant users and groups access to
        Amazon Web Services account resources, use CreateAccountAssignment .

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
            await self._with_raw_response.create_permission_set(x_amz_target, request_options=request_options)
        )

    async def delete_account_assignment(
        self,
        x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes a principal's access from a specified Amazon Web Services account using a specified permission set.
        After a successful response, call DescribeAccountAssignmentDeletionStatus to describe the status of an
        assignment deletion request.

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
            await self._with_raw_response.delete_account_assignment(x_amz_target, request_options=request_options)
        )

    async def delete_inline_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the inline policy from a specified permission set.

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
            await self._with_raw_response.delete_inline_policy_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance
        and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are
        received from an identity source and any custom attributes you have previously configured will not be passed.
        For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            await self._with_raw_response.delete_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def delete_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified permission set.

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
            await self._with_raw_response.delete_permission_set(x_amz_target, request_options=request_options)
        )

    async def delete_permissions_boundary_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the permissions boundary from a specified PermissionSet.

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
            await self._with_raw_response.delete_permissions_boundary_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the assignment creation request.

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
            await self._with_raw_response.describe_account_assignment_creation_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status of the assignment deletion request.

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
            await self._with_raw_response.describe_account_assignment_deletion_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the list of IAM Identity Center identity store attributes that have been configured to work with
        attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return
        attributes configured and sent by an external identity provider. For more information about ABAC, see
        Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            await self._with_raw_response.describe_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def describe_permission_set(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Gets the details of the permission set.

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
            await self._with_raw_response.describe_permission_set(x_amz_target, request_options=request_options)
        )

    async def describe_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the status for the given permission set provisioning request.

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
            await self._with_raw_response.describe_permission_set_provisioning_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def detach_customer_managed_policy_reference_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the specified customer managed policy from the specified PermissionSet.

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
            await self._with_raw_response.detach_customer_managed_policy_reference_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def detach_managed_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.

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
            await self._with_raw_response.detach_managed_policy_from_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_inline_policy_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains the inline policy assigned to the permission set.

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
            await self._with_raw_response.get_inline_policy_for_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_permissions_boundary_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Obtains the permissions boundary for a specified PermissionSet.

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
            await self._with_raw_response.get_permissions_boundary_for_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity
        Center instance.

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
            await self._with_raw_response.list_account_assignment_creation_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity
        Center instance.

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
            await self._with_raw_response.list_account_assignment_deletion_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_account_assignments(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the assignee of the specified Amazon Web Services account with the specified permission set.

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
            await self._with_raw_response.list_account_assignments(x_amz_target, request_options=request_options)
        )

    async def list_accounts_for_provisioned_permission_set(
        self,
        x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the Amazon Web Services accounts where the specified permission set is provisioned.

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
            await self._with_raw_response.list_accounts_for_provisioned_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_customer_managed_policy_references_in_permission_set(
        self,
        x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all customer managed policies attached to a specified PermissionSet.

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
            await self._with_raw_response.list_customer_managed_policy_references_in_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ThrottlingException ValidationException ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    async def list_managed_policies_in_permission_set(
        self,
        x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the Amazon Web Services managed policy that is attached to a specified permission set.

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
            await self._with_raw_response.list_managed_policies_in_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.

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
            await self._with_raw_response.list_permission_set_provisioning_status(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_permission_sets(
        self,
        x_amz_target: XAmzTargetListPermissionSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the PermissionSets in an IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException InternalServerException ResourceNotFoundException ThrottlingException
                ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_permission_sets(x_amz_target, request_options=request_options))

    async def list_permission_sets_provisioned_to_account(
        self,
        x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists all the permission sets that are provisioned to a specified Amazon Web Services account.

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
            await self._with_raw_response.list_permission_sets_provisioned_to_account(
                x_amz_target, request_options=request_options
            ),
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Lists the tags that are attached to a specified resource.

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
            await self._with_raw_response.list_tags_for_resource(x_amz_target, request_options=request_options)
        )

    async def provision_permission_set(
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
            await self._with_raw_response.provision_permission_set(x_amz_target, request_options=request_options)
        )

    async def put_inline_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an inline policy to a permission set. If the permission set is already referenced by one or more
        account assignments, you will need to call ProvisionPermissionSet after this action to apply the corresponding
        IAM policy updates to all assigned accounts.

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
            await self._with_raw_response.put_inline_policy_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def put_permissions_boundary_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a
        permissions boundary.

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
            await self._with_raw_response.put_permissions_boundary_to_permission_set(
                x_amz_target, request_options=request_options
            ),
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Associates a set of tags with a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ServiceQuotaExceededException ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.tag_resource(x_amz_target, request_options=request_options))

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Disassociates a set of tags from a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: AccessDeniedException ConflictException InternalServerException ResourceNotFoundException
                ThrottlingException ValidationException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.untag_resource(x_amz_target, request_options=request_options))

    async def update_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center
        instance for attributes-based access control (ABAC). When using an external identity provider as an identity
        source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the
        IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center
        replaces the attribute value with the value from the IAM Identity Center identity store. For more information
        about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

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
            await self._with_raw_response.update_instance_access_control_attribute_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def update_permission_set(
        self,
        x_amz_target: XAmzTargetUpdatePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Updates an existing permission set.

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
            await self._with_raw_response.update_permission_set(x_amz_target, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncAwsSingleSignOnAdminWithRawResponse:
        return self._with_raw_response


class AwsSingleSignOnAdminWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def attach_customer_managed_policy_reference_to_permission_set(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody]:
        """Attaches the specified customer managed policy to the specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachCustomerManagedPolicyReferenceToPermissionSet"),
            headers=[
                param[XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_customer_managed_policy_reference_to_permission_set_error_mapper,
            request_options=request_options,
        )

    def attach_managed_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachManagedPolicyToPermissionSetErrorBody]:
        """Attaches an Amazon Web Services managed policy ARN to a permission set. If the permission set is already
        referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this
        operation. Calling ProvisionPermissionSet applies the corresponding IAM policy updates to all assigned accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachManagedPolicyToPermissionSet"),
            headers=[
                param[XAmzTargetAttachManagedPolicyToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=attach_managed_policy_to_permission_set_error_mapper,
            request_options=request_options,
        )

    def create_account_assignment(
        self,
        x_amz_target: XAmzTargetCreateAccountAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccountAssignmentErrorBody]:
        """Assigns access to a principal for a specified Amazon Web Services account using a specified permission set.
        The term principal here refers to a user or group that is defined in IAM Identity Center. As part of a
        successful CreateAccountAssignment call, the specified permission set will automatically be provisioned to the
        account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If
        the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts
        will not be updated automatically. In this case, you must call ProvisionPermissionSet to make these updates.
        After a successful response, call DescribeAccountAssignmentCreationStatus to describe the status of an
        assignment creation request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccountAssignment"),
            headers=[
                param[XAmzTargetCreateAccountAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_account_assignment_error_mapper,
            request_options=request_options,
        )

    def create_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceAccessControlAttributeConfigurationErrorBody]:
        """Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance.
        You can also specify new attributes to add to your ABAC configuration during the enabling process. For more
        information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide. After a
        successful response, call DescribeInstanceAccessControlAttributeConfiguration to validate that
        InstanceAccessControlAttributeConfiguration was created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    def create_permission_set(
        self, x_amz_target: XAmzTargetCreatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePermissionSetErrorBody]:
        """Creates a permission set within a specified IAM Identity Center instance. To grant users and groups access to
        Amazon Web Services account resources, use CreateAccountAssignment .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePermissionSet"),
            headers=[
                param[XAmzTargetCreatePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_permission_set_error_mapper,
            request_options=request_options,
        )

    def delete_account_assignment(
        self,
        x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountAssignmentErrorBody]:
        """Deletes a principal's access from a specified Amazon Web Services account using a specified permission set.
        After a successful response, call DescribeAccountAssignmentDeletionStatus to describe the status of an
        assignment deletion request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountAssignment"),
            headers=[
                param[XAmzTargetDeleteAccountAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_account_assignment_error_mapper,
            request_options=request_options,
        )

    def delete_inline_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInlinePolicyFromPermissionSetErrorBody]:
        """Deletes the inline policy from a specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInlinePolicyFromPermissionSet"),
            headers=[
                param[XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_inline_policy_from_permission_set_error_mapper,
            request_options=request_options,
        )

    def delete_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceAccessControlAttributeConfigurationErrorBody]:
        """Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance
        and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are
        received from an identity source and any custom attributes you have previously configured will not be passed.
        For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    def delete_permission_set(
        self, x_amz_target: XAmzTargetDeletePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DeletePermissionSetErrorBody]:
        """Deletes the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePermissionSet"),
            headers=[
                param[XAmzTargetDeletePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_permission_set_error_mapper,
            request_options=request_options,
        )

    def delete_permissions_boundary_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePermissionsBoundaryFromPermissionSetErrorBody]:
        """Deletes the permissions boundary from a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePermissionsBoundaryFromPermissionSet"),
            headers=[
                param[XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=delete_permissions_boundary_from_permission_set_error_mapper,
            request_options=request_options,
        )

    def describe_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountAssignmentCreationStatusErrorBody]:
        """Describes the status of the assignment creation request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAssignmentCreationStatus"),
            headers=[
                param[XAmzTargetDescribeAccountAssignmentCreationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_account_assignment_creation_status_error_mapper,
            request_options=request_options,
        )

    def describe_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountAssignmentDeletionStatusErrorBody]:
        """Describes the status of the assignment deletion request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAssignmentDeletionStatus"),
            headers=[
                param[XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_account_assignment_deletion_status_error_mapper,
            request_options=request_options,
        )

    def describe_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceAccessControlAttributeConfigurationErrorBody]:
        """Returns the list of IAM Identity Center identity store attributes that have been configured to work with
        attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return
        attributes configured and sent by an external identity provider. For more information about ABAC, see
        Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    def describe_permission_set(
        self, x_amz_target: XAmzTargetDescribePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribePermissionSetErrorBody]:
        """Gets the details of the permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePermissionSet"),
            headers=[
                param[XAmzTargetDescribePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_permission_set_error_mapper,
            request_options=request_options,
        )

    def describe_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePermissionSetProvisioningStatusErrorBody]:
        """Describes the status for the given permission set provisioning request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePermissionSetProvisioningStatus"),
            headers=[
                param[XAmzTargetDescribePermissionSetProvisioningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_permission_set_provisioning_status_error_mapper,
            request_options=request_options,
        )

    def detach_customer_managed_policy_reference_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody]:
        """Detaches the specified customer managed policy from the specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachCustomerManagedPolicyReferenceFromPermissionSet"),
            headers=[
                param[XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_customer_managed_policy_reference_from_permission_set_error_mapper,
            request_options=request_options,
        )

    def detach_managed_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachManagedPolicyFromPermissionSetErrorBody]:
        """Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachManagedPolicyFromPermissionSet"),
            headers=[
                param[XAmzTargetDetachManagedPolicyFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=detach_managed_policy_from_permission_set_error_mapper,
            request_options=request_options,
        )

    def get_inline_policy_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInlinePolicyForPermissionSetErrorBody]:
        """Obtains the inline policy assigned to the permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInlinePolicyForPermissionSet"),
            headers=[
                param[XAmzTargetGetInlinePolicyForPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_inline_policy_for_permission_set_error_mapper,
            request_options=request_options,
        )

    def get_permissions_boundary_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPermissionsBoundaryForPermissionSetErrorBody]:
        """Obtains the permissions boundary for a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPermissionsBoundaryForPermissionSet"),
            headers=[
                param[XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_permissions_boundary_for_permission_set_error_mapper,
            request_options=request_options,
        )

    def list_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentCreationStatusErrorBody]:
        """Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity
        Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentCreationStatus"),
            headers=[
                param[XAmzTargetListAccountAssignmentCreationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_assignment_creation_status_error_mapper,
            request_options=request_options,
        )

    def list_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentDeletionStatusErrorBody]:
        """Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity
        Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentDeletionStatus"),
            headers=[
                param[XAmzTargetListAccountAssignmentDeletionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_assignment_deletion_status_error_mapper,
            request_options=request_options,
        )

    def list_account_assignments(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentsErrorBody]:
        """Lists the assignee of the specified Amazon Web Services account with the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignments"),
            headers=[
                param[XAmzTargetListAccountAssignmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_account_assignments_error_mapper,
            request_options=request_options,
        )

    def list_accounts_for_provisioned_permission_set(
        self,
        x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountsForProvisionedPermissionSetErrorBody]:
        """Lists all the Amazon Web Services accounts where the specified permission set is provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountsForProvisionedPermissionSet"),
            headers=[
                param[XAmzTargetListAccountsForProvisionedPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_accounts_for_provisioned_permission_set_error_mapper,
            request_options=request_options,
        )

    def list_customer_managed_policy_references_in_permission_set(
        self,
        x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCustomerManagedPolicyReferencesInPermissionSetErrorBody]:
        """Lists all customer managed policies attached to a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCustomerManagedPolicyReferencesInPermissionSet"),
            headers=[
                param[XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_customer_managed_policy_references_in_permission_set_error_mapper,
            request_options=request_options,
        )

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    def list_managed_policies_in_permission_set(
        self,
        x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListManagedPoliciesInPermissionSetErrorBody]:
        """Lists the Amazon Web Services managed policy that is attached to a specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListManagedPoliciesInPermissionSet"),
            headers=[
                param[XAmzTargetListManagedPoliciesInPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_managed_policies_in_permission_set_error_mapper,
            request_options=request_options,
        )

    def list_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPermissionSetProvisioningStatusErrorBody]:
        """Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSetProvisioningStatus"),
            headers=[
                param[XAmzTargetListPermissionSetProvisioningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_permission_set_provisioning_status_error_mapper,
            request_options=request_options,
        )

    def list_permission_sets(
        self, x_amz_target: XAmzTargetListPermissionSetsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListPermissionSetsErrorBody]:
        """Lists the PermissionSets in an IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSets"),
            headers=[
                param[XAmzTargetListPermissionSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_permission_sets_error_mapper,
            request_options=request_options,
        )

    def list_permission_sets_provisioned_to_account(
        self,
        x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPermissionSetsProvisionedToAccountErrorBody]:
        """Lists all the permission sets that are provisioned to a specified Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSetsProvisionedToAccount"),
            headers=[
                param[XAmzTargetListPermissionSetsProvisionedToAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_permission_sets_provisioned_to_account_error_mapper,
            request_options=request_options,
        )

    def list_tags_for_resource(
        self, x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags that are attached to a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    def provision_permission_set(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvisionPermissionSetErrorBody]:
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
            error_mapper=provision_permission_set_error_mapper,
            request_options=request_options,
        )

    def put_inline_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutInlinePolicyToPermissionSetErrorBody]:
        """Attaches an inline policy to a permission set. If the permission set is already referenced by one or more
        account assignments, you will need to call ProvisionPermissionSet after this action to apply the corresponding
        IAM policy updates to all assigned accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInlinePolicyToPermissionSet"),
            headers=[
                param[XAmzTargetPutInlinePolicyToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_inline_policy_to_permission_set_error_mapper,
            request_options=request_options,
        )

    def put_permissions_boundary_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutPermissionsBoundaryToPermissionSetErrorBody]:
        """Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a
        permissions boundary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPermissionsBoundaryToPermissionSet"),
            headers=[
                param[XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_permissions_boundary_to_permission_set_error_mapper,
            request_options=request_options,
        )

    def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates a set of tags with a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Disassociates a set of tags from a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    def update_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceAccessControlAttributeConfigurationErrorBody]:
        """Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center
        instance for attributes-based access control (ABAC). When using an external identity provider as an identity
        source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the
        IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center
        replaces the attribute value with the value from the IAM Identity Center identity store. For more information
        about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    def update_permission_set(
        self, x_amz_target: XAmzTargetUpdatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, UpdatePermissionSetErrorBody]:
        """Updates an existing permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePermissionSet"),
            headers=[
                param[XAmzTargetUpdatePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=update_permission_set_error_mapper,
            request_options=request_options,
        )


class AsyncAwsSingleSignOnAdminWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def attach_customer_managed_policy_reference_to_permission_set(
        self,
        x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody]:
        """Attaches the specified customer managed policy to the specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachCustomerManagedPolicyReferenceToPermissionSet"),
            headers=[
                param[XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_customer_managed_policy_reference_to_permission_set_error_mapper,
            request_options=request_options,
        )

    async def attach_managed_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, AttachManagedPolicyToPermissionSetErrorBody]:
        """Attaches an Amazon Web Services managed policy ARN to a permission set. If the permission set is already
        referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this
        operation. Calling ProvisionPermissionSet applies the corresponding IAM policy updates to all assigned accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#AttachManagedPolicyToPermissionSet"),
            headers=[
                param[XAmzTargetAttachManagedPolicyToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=attach_managed_policy_to_permission_set_error_mapper,
            request_options=request_options,
        )

    async def create_account_assignment(
        self,
        x_amz_target: XAmzTargetCreateAccountAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateAccountAssignmentErrorBody]:
        """Assigns access to a principal for a specified Amazon Web Services account using a specified permission set.
        The term principal here refers to a user or group that is defined in IAM Identity Center. As part of a
        successful CreateAccountAssignment call, the specified permission set will automatically be provisioned to the
        account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If
        the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts
        will not be updated automatically. In this case, you must call ProvisionPermissionSet to make these updates.
        After a successful response, call DescribeAccountAssignmentCreationStatus to describe the status of an
        assignment creation request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateAccountAssignment"),
            headers=[
                param[XAmzTargetCreateAccountAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_account_assignment_error_mapper,
            request_options=request_options,
        )

    async def create_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreateInstanceAccessControlAttributeConfigurationErrorBody]:
        """Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance.
        You can also specify new attributes to add to your ABAC configuration during the enabling process. For more
        information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide. After a
        successful response, call DescribeInstanceAccessControlAttributeConfiguration to validate that
        InstanceAccessControlAttributeConfiguration was created.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreateInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    async def create_permission_set(
        self,
        x_amz_target: XAmzTargetCreatePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePermissionSetErrorBody]:
        """Creates a permission set within a specified IAM Identity Center instance. To grant users and groups access to
        Amazon Web Services account resources, use CreateAccountAssignment .

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#CreatePermissionSet"),
            headers=[
                param[XAmzTargetCreatePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_permission_set_error_mapper,
            request_options=request_options,
        )

    async def delete_account_assignment(
        self,
        x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteAccountAssignmentErrorBody]:
        """Deletes a principal's access from a specified Amazon Web Services account using a specified permission set.
        After a successful response, call DescribeAccountAssignmentDeletionStatus to describe the status of an
        assignment deletion request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteAccountAssignment"),
            headers=[
                param[XAmzTargetDeleteAccountAssignmentOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_account_assignment_error_mapper,
            request_options=request_options,
        )

    async def delete_inline_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInlinePolicyFromPermissionSetErrorBody]:
        """Deletes the inline policy from a specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInlinePolicyFromPermissionSet"),
            headers=[
                param[XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_inline_policy_from_permission_set_error_mapper,
            request_options=request_options,
        )

    async def delete_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeleteInstanceAccessControlAttributeConfigurationErrorBody]:
        """Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance
        and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are
        received from an identity source and any custom attributes you have previously configured will not be passed.
        For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeleteInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    async def delete_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePermissionSetErrorBody]:
        """Deletes the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePermissionSet"),
            headers=[
                param[XAmzTargetDeletePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_permission_set_error_mapper,
            request_options=request_options,
        )

    async def delete_permissions_boundary_from_permission_set(
        self,
        x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DeletePermissionsBoundaryFromPermissionSetErrorBody]:
        """Deletes the permissions boundary from a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DeletePermissionsBoundaryFromPermissionSet"),
            headers=[
                param[XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=delete_permissions_boundary_from_permission_set_error_mapper,
            request_options=request_options,
        )

    async def describe_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountAssignmentCreationStatusErrorBody]:
        """Describes the status of the assignment creation request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAssignmentCreationStatus"),
            headers=[
                param[XAmzTargetDescribeAccountAssignmentCreationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_account_assignment_creation_status_error_mapper,
            request_options=request_options,
        )

    async def describe_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeAccountAssignmentDeletionStatusErrorBody]:
        """Describes the status of the assignment deletion request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeAccountAssignmentDeletionStatus"),
            headers=[
                param[XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_account_assignment_deletion_status_error_mapper,
            request_options=request_options,
        )

    async def describe_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeInstanceAccessControlAttributeConfigurationErrorBody]:
        """Returns the list of IAM Identity Center identity store attributes that have been configured to work with
        attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return
        attributes configured and sent by an external identity provider. For more information about ABAC, see
        Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribeInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    async def describe_permission_set(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePermissionSetErrorBody]:
        """Gets the details of the permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePermissionSet"),
            headers=[
                param[XAmzTargetDescribePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_permission_set_error_mapper,
            request_options=request_options,
        )

    async def describe_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePermissionSetProvisioningStatusErrorBody]:
        """Describes the status for the given permission set provisioning request.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DescribePermissionSetProvisioningStatus"),
            headers=[
                param[XAmzTargetDescribePermissionSetProvisioningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_permission_set_provisioning_status_error_mapper,
            request_options=request_options,
        )

    async def detach_customer_managed_policy_reference_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody]:
        """Detaches the specified customer managed policy from the specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachCustomerManagedPolicyReferenceFromPermissionSet"),
            headers=[
                param[XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr](
                    "X-Amz-Target", x_amz_target
                ),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_customer_managed_policy_reference_from_permission_set_error_mapper,
            request_options=request_options,
        )

    async def detach_managed_policy_from_permission_set(
        self,
        x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DetachManagedPolicyFromPermissionSetErrorBody]:
        """Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#DetachManagedPolicyFromPermissionSet"),
            headers=[
                param[XAmzTargetDetachManagedPolicyFromPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=detach_managed_policy_from_permission_set_error_mapper,
            request_options=request_options,
        )

    async def get_inline_policy_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetInlinePolicyForPermissionSetErrorBody]:
        """Obtains the inline policy assigned to the permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetInlinePolicyForPermissionSet"),
            headers=[
                param[XAmzTargetGetInlinePolicyForPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_inline_policy_for_permission_set_error_mapper,
            request_options=request_options,
        )

    async def get_permissions_boundary_for_permission_set(
        self,
        x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPermissionsBoundaryForPermissionSetErrorBody]:
        """Obtains the permissions boundary for a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#GetPermissionsBoundaryForPermissionSet"),
            headers=[
                param[XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_permissions_boundary_for_permission_set_error_mapper,
            request_options=request_options,
        )

    async def list_account_assignment_creation_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentCreationStatusErrorBody]:
        """Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity
        Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentCreationStatus"),
            headers=[
                param[XAmzTargetListAccountAssignmentCreationStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_assignment_creation_status_error_mapper,
            request_options=request_options,
        )

    async def list_account_assignment_deletion_status(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentDeletionStatusErrorBody]:
        """Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity
        Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignmentDeletionStatus"),
            headers=[
                param[XAmzTargetListAccountAssignmentDeletionStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_assignment_deletion_status_error_mapper,
            request_options=request_options,
        )

    async def list_account_assignments(
        self,
        x_amz_target: XAmzTargetListAccountAssignmentsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountAssignmentsErrorBody]:
        """Lists the assignee of the specified Amazon Web Services account with the specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountAssignments"),
            headers=[
                param[XAmzTargetListAccountAssignmentsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_account_assignments_error_mapper,
            request_options=request_options,
        )

    async def list_accounts_for_provisioned_permission_set(
        self,
        x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListAccountsForProvisionedPermissionSetErrorBody]:
        """Lists all the Amazon Web Services accounts where the specified permission set is provisioned.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListAccountsForProvisionedPermissionSet"),
            headers=[
                param[XAmzTargetListAccountsForProvisionedPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_accounts_for_provisioned_permission_set_error_mapper,
            request_options=request_options,
        )

    async def list_customer_managed_policy_references_in_permission_set(
        self,
        x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListCustomerManagedPolicyReferencesInPermissionSetErrorBody]:
        """Lists all customer managed policies attached to a specified PermissionSet.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListCustomerManagedPolicyReferencesInPermissionSet"),
            headers=[
                param[XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_customer_managed_policy_references_in_permission_set_error_mapper,
            request_options=request_options,
        )

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Lists the details of the organization and account instances of IAM Identity Center that were created in or
        visible to the account calling this API.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    async def list_managed_policies_in_permission_set(
        self,
        x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListManagedPoliciesInPermissionSetErrorBody]:
        """Lists the Amazon Web Services managed policy that is attached to a specified permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListManagedPoliciesInPermissionSet"),
            headers=[
                param[XAmzTargetListManagedPoliciesInPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_managed_policies_in_permission_set_error_mapper,
            request_options=request_options,
        )

    async def list_permission_set_provisioning_status(
        self,
        x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPermissionSetProvisioningStatusErrorBody]:
        """Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSetProvisioningStatus"),
            headers=[
                param[XAmzTargetListPermissionSetProvisioningStatusOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_permission_set_provisioning_status_error_mapper,
            request_options=request_options,
        )

    async def list_permission_sets(
        self,
        x_amz_target: XAmzTargetListPermissionSetsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPermissionSetsErrorBody]:
        """Lists the PermissionSets in an IAM Identity Center instance.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSets"),
            headers=[
                param[XAmzTargetListPermissionSetsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_permission_sets_error_mapper,
            request_options=request_options,
        )

    async def list_permission_sets_provisioned_to_account(
        self,
        x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListPermissionSetsProvisionedToAccountErrorBody]:
        """Lists all the permission sets that are provisioned to a specified Amazon Web Services account.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListPermissionSetsProvisionedToAccount"),
            headers=[
                param[XAmzTargetListPermissionSetsProvisionedToAccountOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_permission_sets_provisioned_to_account_error_mapper,
            request_options=request_options,
        )

    async def list_tags_for_resource(
        self,
        x_amz_target: XAmzTargetListTagsForResourceOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListTagsForResourceErrorBody]:
        """Lists the tags that are attached to a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#ListTagsForResource"),
            headers=[
                param[XAmzTargetListTagsForResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_tags_for_resource_error_mapper,
            request_options=request_options,
        )

    async def provision_permission_set(
        self,
        x_amz_target: XAmzTargetProvisionPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ProvisionPermissionSetErrorBody]:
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
            error_mapper=provision_permission_set_error_mapper,
            request_options=request_options,
        )

    async def put_inline_policy_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutInlinePolicyToPermissionSetErrorBody]:
        """Attaches an inline policy to a permission set. If the permission set is already referenced by one or more
        account assignments, you will need to call ProvisionPermissionSet after this action to apply the corresponding
        IAM policy updates to all assigned accounts.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutInlinePolicyToPermissionSet"),
            headers=[
                param[XAmzTargetPutInlinePolicyToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_inline_policy_to_permission_set_error_mapper,
            request_options=request_options,
        )

    async def put_permissions_boundary_to_permission_set(
        self,
        x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutPermissionsBoundaryToPermissionSetErrorBody]:
        """Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a
        permissions boundary.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#PutPermissionsBoundaryToPermissionSet"),
            headers=[
                param[XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_permissions_boundary_to_permission_set_error_mapper,
            request_options=request_options,
        )

    async def tag_resource(
        self, x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TagResourceErrorBody]:
        """Associates a set of tags with a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#TagResource"),
            headers=[
                param[XAmzTargetTagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=tag_resource_error_mapper,
            request_options=request_options,
        )

    async def untag_resource(
        self, x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, UntagResourceErrorBody]:
        """Disassociates a set of tags from a specified resource.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UntagResource"),
            headers=[
                param[XAmzTargetUntagResourceOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=untag_resource_error_mapper,
            request_options=request_options,
        )

    async def update_instance_access_control_attribute_configuration(
        self,
        x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdateInstanceAccessControlAttributeConfigurationErrorBody]:
        """Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center
        instance for attributes-based access control (ABAC). When using an external identity provider as an identity
        source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the
        IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center
        replaces the attribute value with the value from the IAM Identity Center identity store. For more information
        about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdateInstanceAccessControlAttributeConfiguration"),
            headers=[
                param[XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_instance_access_control_attribute_configuration_error_mapper,
            request_options=request_options,
        )

    async def update_permission_set(
        self,
        x_amz_target: XAmzTargetUpdatePermissionSetOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, UpdatePermissionSetErrorBody]:
        """Updates an existing permission set.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/#UpdatePermissionSet"),
            headers=[
                param[XAmzTargetUpdatePermissionSetOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=update_permission_set_error_mapper,
            request_options=request_options,
        )
