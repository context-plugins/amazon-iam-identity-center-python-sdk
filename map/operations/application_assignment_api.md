<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationAssignmentApi — operations

Accessor: `client.application_assignment_api` · Source: `amazon_iam_identity_center/apis/application_assignment_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_assignment_api.create_application_assignment

- **Route**: `POST /#CreateApplicationAssignment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_application_assignment(x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApplicationAssignmentErrorBody]`
- **Error**: `CreateApplicationAssignmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_assignment_api.py` |
| `CreateApplicationAssignmentErrorBody` | `amazon_iam_identity_center/errors/create_application_assignment_error.py` |

### client.application_assignment_api.delete_application_assignment

- **Route**: `POST /#DeleteApplicationAssignment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application_assignment(x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationAssignmentErrorBody]`
- **Error**: `DeleteApplicationAssignmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationAssignmentOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_application_assignment.py` |
| `DeleteApplicationAssignmentErrorBody` | `amazon_iam_identity_center/errors/delete_application_assignment_error.py` |

### client.application_assignment_api.describe_application_assignment

- **Route**: `POST /#DescribeApplicationAssignment`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application_assignment(x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApplicationAssignmentErrorBody]`
- **Error**: `DescribeApplicationAssignmentErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApplicationAssignmentOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_application_assignment.py` |
| `DescribeApplicationAssignmentErrorBody` | `amazon_iam_identity_center/errors/describe_application_assignment_error.py` |

### client.application_assignment_api.list_application_assignments

- **Route**: `POST /#ListApplicationAssignments`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_assignments(x_amz_target: XAmzTargetListApplicationAssignmentsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationAssignmentsErrorBody]`
- **Error**: `ListApplicationAssignmentsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationAssignmentsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_assignments.py` |
| `ListApplicationAssignmentsErrorBody` | `amazon_iam_identity_center/errors/list_application_assignments_error.py` |

### client.application_assignment_api.list_application_assignments_for_principal

- **Route**: `POST /#ListApplicationAssignmentsForPrincipal`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_assignments_for_principal(x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationAssignmentsForPrincipalErrorBody]`
- **Error**: `ListApplicationAssignmentsForPrincipalErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationAssignmentsForPrincipalOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_assignments_for_principal.py` |
| `ListApplicationAssignmentsForPrincipalErrorBody` | `amazon_iam_identity_center/errors/list_application_assignments_for_principal_error.py` |

