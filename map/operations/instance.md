<!-- Generated file — do not edit; regenerated with the SDK. -->

# Instance — operations

Accessor: `client.instance` · Source: `amazon_iam_identity_center/apis/instance.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance.create_instance

- **Route**: `POST /#CreateInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance(x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceErrorBody]`
- **Error**: `CreateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnInstanceApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_instance_api.py` |
| `CreateInstanceErrorBody` | `amazon_iam_identity_center/errors/create_instance_error.py` |

### client.instance.delete_instance

- **Route**: `POST /#DeleteInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance(x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceErrorBody]`
- **Error**: `DeleteInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteInstanceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_instance.py` |
| `DeleteInstanceErrorBody` | `amazon_iam_identity_center/errors/delete_instance_error.py` |

### client.instance.describe_instance

- **Route**: `POST /#DescribeInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_instance(x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeInstanceErrorBody]`
- **Error**: `DescribeInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeInstanceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_instance.py` |
| `DescribeInstanceErrorBody` | `amazon_iam_identity_center/errors/describe_instance_error.py` |

### client.instance.list_instances2

- **Route**: `POST /#ListInstances`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instances2(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstances2ErrorBody]`
- **Error**: `ListInstances2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstancesOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_instances.py` |
| `ListInstances2ErrorBody` | `amazon_iam_identity_center/errors/list_instances2_error.py` |

### client.instance.update_instance

- **Route**: `POST /#UpdateInstance`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_instance(x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateInstanceErrorBody]`
- **Error**: `UpdateInstanceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateInstanceOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_instance.py` |
| `UpdateInstanceErrorBody` | `amazon_iam_identity_center/errors/update_instance_error.py` |

