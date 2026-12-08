<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationGrant — operations

Accessor: `client.application_grant` · Source: `amazon_iam_identity_center/apis/application_grant.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_grant.delete_application_grant

- **Route**: `POST /#DeleteApplicationGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application_grant(x_amz_target: XAmzTargetDeleteApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationGrantErrorBody]`
- **Error**: `DeleteApplicationGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationGrantOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_application_grant.py` |
| `DeleteApplicationGrantErrorBody` | `amazon_iam_identity_center/errors/delete_application_grant_error.py` |

### client.application_grant.get_application_grant

- **Route**: `POST /#GetApplicationGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application_grant(x_amz_target: XAmzTargetGetApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationGrantErrorBody]`
- **Error**: `GetApplicationGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationGrantOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_application_grant.py` |
| `GetApplicationGrantErrorBody` | `amazon_iam_identity_center/errors/get_application_grant_error.py` |

### client.application_grant.list_application_grants

- **Route**: `POST /#ListApplicationGrants`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_grants(x_amz_target: XAmzTargetListApplicationGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationGrantsErrorBody]`
- **Error**: `ListApplicationGrantsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationGrantsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_grants.py` |
| `ListApplicationGrantsErrorBody` | `amazon_iam_identity_center/errors/list_application_grants_error.py` |

### client.application_grant.put_application_grant

- **Route**: `POST /#PutApplicationGrant`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_application_grant(x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApplicationGrantErrorBody]`
- **Error**: `PutApplicationGrantErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_grant_api.py` |
| `PutApplicationGrantErrorBody` | `amazon_iam_identity_center/errors/put_application_grant_error.py` |

