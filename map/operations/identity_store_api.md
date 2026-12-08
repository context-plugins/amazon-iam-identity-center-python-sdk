<!-- Generated file — do not edit; regenerated with the SDK. -->

# IdentityStoreApi — operations

Accessor: `client.identity_store_api` · Source: `amazon_iam_identity_center/apis/identity_store_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.identity_store_api.describe_identity_store

- **Route**: `POST /#DescribeIdentityStore`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def describe_identity_store(x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeIdentityStoreErrorBody]`
- **Error**: `DescribeIdentityStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_identity_store_api.py` |
| `DescribeIdentityStoreErrorBody` | `amazon_iam_identity_center/errors/describe_identity_store_error.py` |

### client.identity_store_api.list_identity_stores

- **Route**: `POST /#ListIdentityStores`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def list_identity_stores(x_amz_target: XAmzTargetListIdentityStoresOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListIdentityStoresErrorBody]`
- **Error**: `ListIdentityStoresErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListIdentityStoresOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_identity_stores.py` |
| `ListIdentityStoresErrorBody` | `amazon_iam_identity_center/errors/list_identity_stores_error.py` |

### client.identity_store_api.update_identity_store

- **Route**: `POST /#UpdateIdentityStore`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def update_identity_store(x_amz_target: XAmzTargetUpdateIdentityStoreOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateIdentityStoreErrorBody]`
- **Error**: `UpdateIdentityStoreErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateIdentityStoreOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_identity_store.py` |
| `UpdateIdentityStoreErrorBody` | `amazon_iam_identity_center/errors/update_identity_store_error.py` |

