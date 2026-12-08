<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationAccessScope — operations

Accessor: `client.application_access_scope` · Source: `amazon_iam_identity_center/apis/application_access_scope.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_access_scope.delete_application_access_scope

- **Route**: `POST /#DeleteApplicationAccessScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application_access_scope(x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationAccessScopeErrorBody]`
- **Error**: `DeleteApplicationAccessScopeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationAccessScopeOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_application_access_scope.py` |
| `DeleteApplicationAccessScopeErrorBody` | `amazon_iam_identity_center/errors/delete_application_access_scope_error.py` |

### client.application_access_scope.get_application_access_scope

- **Route**: `POST /#GetApplicationAccessScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application_access_scope(x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationAccessScopeErrorBody]`
- **Error**: `GetApplicationAccessScopeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationAccessScopeOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_application_access_scope.py` |
| `GetApplicationAccessScopeErrorBody` | `amazon_iam_identity_center/errors/get_application_access_scope_error.py` |

### client.application_access_scope.list_application_access_scopes

- **Route**: `POST /#ListApplicationAccessScopes`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_access_scopes(x_amz_target: XAmzTargetListApplicationAccessScopesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationAccessScopesErrorBody]`
- **Error**: `ListApplicationAccessScopesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationAccessScopesOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_access_scopes.py` |
| `ListApplicationAccessScopesErrorBody` | `amazon_iam_identity_center/errors/list_application_access_scopes_error.py` |

### client.application_access_scope.put_application_access_scope

- **Route**: `POST /#PutApplicationAccessScope`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_application_access_scope(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApplicationAccessScopeErrorBody]`
- **Error**: `PutApplicationAccessScopeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target.py` |
| `PutApplicationAccessScopeErrorBody` | `amazon_iam_identity_center/errors/put_application_access_scope_error.py` |

