<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationApi — operations

Accessor: `client.application_api` · Source: `amazon_iam_identity_center/apis/application_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_api.create_application

- **Route**: `POST /#CreateApplication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_application(x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnApplicationApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_api.py` |
| `CreateApplicationErrorBody` | `amazon_iam_identity_center/errors/create_application_error.py` |

### client.application_api.delete_application

- **Route**: `POST /#DeleteApplication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_application.py` |
| `DeleteApplicationErrorBody` | `amazon_iam_identity_center/errors/delete_application_error.py` |

### client.application_api.describe_application

- **Route**: `POST /#DescribeApplication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_application(x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeApplicationErrorBody]`
- **Error**: `DescribeApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeApplicationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_application.py` |
| `DescribeApplicationErrorBody` | `amazon_iam_identity_center/errors/describe_application_error.py` |

### client.application_api.list_applications

- **Route**: `POST /#ListApplications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_applications.py` |
| `ListApplicationsErrorBody` | `amazon_iam_identity_center/errors/list_applications_error.py` |

### client.application_api.update_application

- **Route**: `POST /#UpdateApplication`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateApplicationOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_application.py` |
| `UpdateApplicationErrorBody` | `amazon_iam_identity_center/errors/update_application_error.py` |

