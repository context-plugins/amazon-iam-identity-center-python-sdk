<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsSingleSignOnAdmin — operations

Accessor: `client.aws_single_sign_on_admin` · Source: `amazon_iam_identity_center/apis/aws_single_sign_on_admin.py` · 37 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_single_sign_on_admin.attach_customer_managed_policy_reference_to_permission_set

- **Route**: `POST /#AttachCustomerManagedPolicyReferenceToPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_customer_managed_policy_reference_to_permission_set(x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody]`
- **Error**: `AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_aws_single_sign_on_admin_api.py` |
| `AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody` | `amazon_iam_identity_center/errors/attach_customer_managed_policy_reference_to_permission_set_error.py` |

### client.aws_single_sign_on_admin.attach_managed_policy_to_permission_set

- **Route**: `POST /#AttachManagedPolicyToPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_managed_policy_to_permission_set(x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachManagedPolicyToPermissionSetErrorBody]`
- **Error**: `AttachManagedPolicyToPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAttachManagedPolicyToPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_attach_managed_policy_to_permission_set.py` |
| `AttachManagedPolicyToPermissionSetErrorBody` | `amazon_iam_identity_center/errors/attach_managed_policy_to_permission_set_error.py` |

### client.aws_single_sign_on_admin.create_account_assignment

- **Route**: `POST /#CreateAccountAssignment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_account_assignment(x_amz_target: XAmzTargetCreateAccountAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAccountAssignmentErrorBody]`
- **Error**: `CreateAccountAssignmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateAccountAssignmentOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_account_assignment.py` |
| `CreateAccountAssignmentErrorBody` | `amazon_iam_identity_center/errors/create_account_assignment_error.py` |

### client.aws_single_sign_on_admin.create_instance_access_control_attribute_configuration

- **Route**: `POST /#CreateInstanceAccessControlAttributeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceAccessControlAttributeConfigurationErrorBody]`
- **Error**: `CreateInstanceAccessControlAttributeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_instance_access_control_attribute_configuration.py` |
| `CreateInstanceAccessControlAttributeConfigurationErrorBody` | `amazon_iam_identity_center/errors/create_instance_access_control_attribute_configuration_error.py` |

### client.aws_single_sign_on_admin.create_permission_set

- **Route**: `POST /#CreatePermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_permission_set(x_amz_target: XAmzTargetCreatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePermissionSetErrorBody]`
- **Error**: `CreatePermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_permission_set.py` |
| `CreatePermissionSetErrorBody` | `amazon_iam_identity_center/errors/create_permission_set_error.py` |

### client.aws_single_sign_on_admin.delete_account_assignment

- **Route**: `POST /#DeleteAccountAssignment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_account_assignment(x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccountAssignmentErrorBody]`
- **Error**: `DeleteAccountAssignmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteAccountAssignmentOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_account_assignment.py` |
| `DeleteAccountAssignmentErrorBody` | `amazon_iam_identity_center/errors/delete_account_assignment_error.py` |

### client.aws_single_sign_on_admin.delete_inline_policy_from_permission_set

- **Route**: `POST /#DeleteInlinePolicyFromPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_inline_policy_from_permission_set(x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInlinePolicyFromPermissionSetErrorBody]`
- **Error**: `DeleteInlinePolicyFromPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_inline_policy_from_permission_set.py` |
| `DeleteInlinePolicyFromPermissionSetErrorBody` | `amazon_iam_identity_center/errors/delete_inline_policy_from_permission_set_error.py` |

### client.aws_single_sign_on_admin.delete_instance_access_control_attribute_configuration

- **Route**: `POST /#DeleteInstanceAccessControlAttributeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceAccessControlAttributeConfigurationErrorBody]`
- **Error**: `DeleteInstanceAccessControlAttributeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_instance_access_control_attribute_configuration.py` |
| `DeleteInstanceAccessControlAttributeConfigurationErrorBody` | `amazon_iam_identity_center/errors/delete_instance_access_control_attribute_configuration_error.py` |

### client.aws_single_sign_on_admin.delete_permission_set

- **Route**: `POST /#DeletePermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_permission_set(x_amz_target: XAmzTargetDeletePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePermissionSetErrorBody]`
- **Error**: `DeletePermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_permission_set.py` |
| `DeletePermissionSetErrorBody` | `amazon_iam_identity_center/errors/delete_permission_set_error.py` |

### client.aws_single_sign_on_admin.delete_permissions_boundary_from_permission_set

- **Route**: `POST /#DeletePermissionsBoundaryFromPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_permissions_boundary_from_permission_set(x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeletePermissionsBoundaryFromPermissionSetErrorBody]`
- **Error**: `DeletePermissionsBoundaryFromPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_permissions_boundary_from_permission_set.py` |
| `DeletePermissionsBoundaryFromPermissionSetErrorBody` | `amazon_iam_identity_center/errors/delete_permissions_boundary_from_permission_set_error.py` |

### client.aws_single_sign_on_admin.describe_account_assignment_creation_status

- **Route**: `POST /#DescribeAccountAssignmentCreationStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_assignment_creation_status(x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccountAssignmentCreationStatusErrorBody]`
- **Error**: `DescribeAccountAssignmentCreationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAccountAssignmentCreationStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_account_assignment_creation_status.py` |
| `DescribeAccountAssignmentCreationStatusErrorBody` | `amazon_iam_identity_center/errors/describe_account_assignment_creation_status_error.py` |

### client.aws_single_sign_on_admin.describe_account_assignment_deletion_status

- **Route**: `POST /#DescribeAccountAssignmentDeletionStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_account_assignment_deletion_status(x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeAccountAssignmentDeletionStatusErrorBody]`
- **Error**: `DescribeAccountAssignmentDeletionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_account_assignment_deletion_status.py` |
| `DescribeAccountAssignmentDeletionStatusErrorBody` | `amazon_iam_identity_center/errors/describe_account_assignment_deletion_status_error.py` |

### client.aws_single_sign_on_admin.describe_instance_access_control_attribute_configuration

- **Route**: `POST /#DescribeInstanceAccessControlAttributeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstanceAccessControlAttributeConfigurationErrorBody]`
- **Error**: `DescribeInstanceAccessControlAttributeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_instance_access_control_attribute_configuration.py` |
| `DescribeInstanceAccessControlAttributeConfigurationErrorBody` | `amazon_iam_identity_center/errors/describe_instance_access_control_attribute_configuration_error.py` |

### client.aws_single_sign_on_admin.describe_permission_set

- **Route**: `POST /#DescribePermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_permission_set(x_amz_target: XAmzTargetDescribePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePermissionSetErrorBody]`
- **Error**: `DescribePermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_permission_set.py` |
| `DescribePermissionSetErrorBody` | `amazon_iam_identity_center/errors/describe_permission_set_error.py` |

### client.aws_single_sign_on_admin.describe_permission_set_provisioning_status

- **Route**: `POST /#DescribePermissionSetProvisioningStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_permission_set_provisioning_status(x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePermissionSetProvisioningStatusErrorBody]`
- **Error**: `DescribePermissionSetProvisioningStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePermissionSetProvisioningStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_permission_set_provisioning_status.py` |
| `DescribePermissionSetProvisioningStatusErrorBody` | `amazon_iam_identity_center/errors/describe_permission_set_provisioning_status_error.py` |

### client.aws_single_sign_on_admin.detach_customer_managed_policy_reference_from_permission_set

- **Route**: `POST /#DetachCustomerManagedPolicyReferenceFromPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_customer_managed_policy_reference_from_permission_set(x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody]`
- **Error**: `DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_detach_customer_managed_policy_reference_from_permission_set.py` |
| `DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody` | `amazon_iam_identity_center/errors/detach_customer_managed_policy_reference_from_permission_set_error.py` |

### client.aws_single_sign_on_admin.detach_managed_policy_from_permission_set

- **Route**: `POST /#DetachManagedPolicyFromPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_managed_policy_from_permission_set(x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachManagedPolicyFromPermissionSetErrorBody]`
- **Error**: `DetachManagedPolicyFromPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDetachManagedPolicyFromPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_detach_managed_policy_from_permission_set.py` |
| `DetachManagedPolicyFromPermissionSetErrorBody` | `amazon_iam_identity_center/errors/detach_managed_policy_from_permission_set_error.py` |

### client.aws_single_sign_on_admin.get_inline_policy_for_permission_set

- **Route**: `POST /#GetInlinePolicyForPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_inline_policy_for_permission_set(x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInlinePolicyForPermissionSetErrorBody]`
- **Error**: `GetInlinePolicyForPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetInlinePolicyForPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_inline_policy_for_permission_set.py` |
| `GetInlinePolicyForPermissionSetErrorBody` | `amazon_iam_identity_center/errors/get_inline_policy_for_permission_set_error.py` |

### client.aws_single_sign_on_admin.get_permissions_boundary_for_permission_set

- **Route**: `POST /#GetPermissionsBoundaryForPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_permissions_boundary_for_permission_set(x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPermissionsBoundaryForPermissionSetErrorBody]`
- **Error**: `GetPermissionsBoundaryForPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_permissions_boundary_for_permission_set.py` |
| `GetPermissionsBoundaryForPermissionSetErrorBody` | `amazon_iam_identity_center/errors/get_permissions_boundary_for_permission_set_error.py` |

### client.aws_single_sign_on_admin.list_account_assignment_creation_status

- **Route**: `POST /#ListAccountAssignmentCreationStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_assignment_creation_status(x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountAssignmentCreationStatusErrorBody]`
- **Error**: `ListAccountAssignmentCreationStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountAssignmentCreationStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignment_creation_status.py` |
| `ListAccountAssignmentCreationStatusErrorBody` | `amazon_iam_identity_center/errors/list_account_assignment_creation_status_error.py` |

### client.aws_single_sign_on_admin.list_account_assignment_deletion_status

- **Route**: `POST /#ListAccountAssignmentDeletionStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_assignment_deletion_status(x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountAssignmentDeletionStatusErrorBody]`
- **Error**: `ListAccountAssignmentDeletionStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountAssignmentDeletionStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignment_deletion_status.py` |
| `ListAccountAssignmentDeletionStatusErrorBody` | `amazon_iam_identity_center/errors/list_account_assignment_deletion_status_error.py` |

### client.aws_single_sign_on_admin.list_account_assignments

- **Route**: `POST /#ListAccountAssignments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_account_assignments(x_amz_target: XAmzTargetListAccountAssignmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountAssignmentsErrorBody]`
- **Error**: `ListAccountAssignmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountAssignmentsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignments.py` |
| `ListAccountAssignmentsErrorBody` | `amazon_iam_identity_center/errors/list_account_assignments_error.py` |

### client.aws_single_sign_on_admin.list_accounts_for_provisioned_permission_set

- **Route**: `POST /#ListAccountsForProvisionedPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_accounts_for_provisioned_permission_set(x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccountsForProvisionedPermissionSetErrorBody]`
- **Error**: `ListAccountsForProvisionedPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListAccountsForProvisionedPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_accounts_for_provisioned_permission_set.py` |
| `ListAccountsForProvisionedPermissionSetErrorBody` | `amazon_iam_identity_center/errors/list_accounts_for_provisioned_permission_set_error.py` |

### client.aws_single_sign_on_admin.list_customer_managed_policy_references_in_permission_set

- **Route**: `POST /#ListCustomerManagedPolicyReferencesInPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_customer_managed_policy_references_in_permission_set(x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListCustomerManagedPolicyReferencesInPermissionSetErrorBody]`
- **Error**: `ListCustomerManagedPolicyReferencesInPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_customer_managed_policy_references_in_permission_set.py` |
| `ListCustomerManagedPolicyReferencesInPermissionSetErrorBody` | `amazon_iam_identity_center/errors/list_customer_managed_policy_references_in_permission_set_error.py` |

### client.aws_single_sign_on_admin.list_instances

- **Route**: `POST /#ListInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstancesErrorBody]`
- **Error**: `ListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstancesOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_instances.py` |
| `ListInstancesErrorBody` | `amazon_iam_identity_center/errors/list_instances_error.py` |

### client.aws_single_sign_on_admin.list_managed_policies_in_permission_set

- **Route**: `POST /#ListManagedPoliciesInPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_managed_policies_in_permission_set(x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListManagedPoliciesInPermissionSetErrorBody]`
- **Error**: `ListManagedPoliciesInPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListManagedPoliciesInPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_managed_policies_in_permission_set.py` |
| `ListManagedPoliciesInPermissionSetErrorBody` | `amazon_iam_identity_center/errors/list_managed_policies_in_permission_set_error.py` |

### client.aws_single_sign_on_admin.list_permission_set_provisioning_status

- **Route**: `POST /#ListPermissionSetProvisioningStatus`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_permission_set_provisioning_status(x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPermissionSetProvisioningStatusErrorBody]`
- **Error**: `ListPermissionSetProvisioningStatusErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPermissionSetProvisioningStatusOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_permission_set_provisioning_status.py` |
| `ListPermissionSetProvisioningStatusErrorBody` | `amazon_iam_identity_center/errors/list_permission_set_provisioning_status_error.py` |

### client.aws_single_sign_on_admin.list_permission_sets

- **Route**: `POST /#ListPermissionSets`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_permission_sets(x_amz_target: XAmzTargetListPermissionSetsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPermissionSetsErrorBody]`
- **Error**: `ListPermissionSetsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPermissionSetsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_permission_sets.py` |
| `ListPermissionSetsErrorBody` | `amazon_iam_identity_center/errors/list_permission_sets_error.py` |

### client.aws_single_sign_on_admin.list_permission_sets_provisioned_to_account

- **Route**: `POST /#ListPermissionSetsProvisionedToAccount`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_permission_sets_provisioned_to_account(x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListPermissionSetsProvisionedToAccountErrorBody]`
- **Error**: `ListPermissionSetsProvisionedToAccountErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListPermissionSetsProvisionedToAccountOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_permission_sets_provisioned_to_account.py` |
| `ListPermissionSetsProvisionedToAccountErrorBody` | `amazon_iam_identity_center/errors/list_permission_sets_provisioned_to_account_error.py` |

### client.aws_single_sign_on_admin.list_tags_for_resource

- **Route**: `POST /#ListTagsForResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTagsForResourceErrorBody]`
- **Error**: `ListTagsForResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTagsForResourceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_tags_for_resource.py` |
| `ListTagsForResourceErrorBody` | `amazon_iam_identity_center/errors/list_tags_for_resource_error.py` |

### client.aws_single_sign_on_admin.provision_permission_set

- **Route**: `POST /#ProvisionPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def provision_permission_set(x_amz_target: XAmzTargetProvisionPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ProvisionPermissionSetErrorBody]`
- **Error**: `ProvisionPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetProvisionPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_provision_permission_set.py` |
| `ProvisionPermissionSetErrorBody` | `amazon_iam_identity_center/errors/provision_permission_set_error.py` |

### client.aws_single_sign_on_admin.put_inline_policy_to_permission_set

- **Route**: `POST /#PutInlinePolicyToPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_inline_policy_to_permission_set(x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutInlinePolicyToPermissionSetErrorBody]`
- **Error**: `PutInlinePolicyToPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutInlinePolicyToPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_put_inline_policy_to_permission_set.py` |
| `PutInlinePolicyToPermissionSetErrorBody` | `amazon_iam_identity_center/errors/put_inline_policy_to_permission_set_error.py` |

### client.aws_single_sign_on_admin.put_permissions_boundary_to_permission_set

- **Route**: `POST /#PutPermissionsBoundaryToPermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_permissions_boundary_to_permission_set(x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutPermissionsBoundaryToPermissionSetErrorBody]`
- **Error**: `PutPermissionsBoundaryToPermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_put_permissions_boundary_to_permission_set.py` |
| `PutPermissionsBoundaryToPermissionSetErrorBody` | `amazon_iam_identity_center/errors/put_permissions_boundary_to_permission_set_error.py` |

### client.aws_single_sign_on_admin.tag_resource

- **Route**: `POST /#TagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagResourceErrorBody]`
- **Error**: `TagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTagResourceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_tag_resource.py` |
| `TagResourceErrorBody` | `amazon_iam_identity_center/errors/tag_resource_error.py` |

### client.aws_single_sign_on_admin.untag_resource

- **Route**: `POST /#UntagResource`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagResourceErrorBody]`
- **Error**: `UntagResourceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUntagResourceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_untag_resource.py` |
| `UntagResourceErrorBody` | `amazon_iam_identity_center/errors/untag_resource_error.py` |

### client.aws_single_sign_on_admin.update_instance_access_control_attribute_configuration

- **Route**: `POST /#UpdateInstanceAccessControlAttributeConfiguration`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInstanceAccessControlAttributeConfigurationErrorBody]`
- **Error**: `UpdateInstanceAccessControlAttributeConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_instance_access_control_attribute_configuration.py` |
| `UpdateInstanceAccessControlAttributeConfigurationErrorBody` | `amazon_iam_identity_center/errors/update_instance_access_control_attribute_configuration_error.py` |

### client.aws_single_sign_on_admin.update_permission_set

- **Route**: `POST /#UpdatePermissionSet`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_permission_set(x_amz_target: XAmzTargetUpdatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdatePermissionSetErrorBody]`
- **Error**: `UpdatePermissionSetErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdatePermissionSetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_permission_set.py` |
| `UpdatePermissionSetErrorBody` | `amazon_iam_identity_center/errors/update_permission_set_error.py` |

