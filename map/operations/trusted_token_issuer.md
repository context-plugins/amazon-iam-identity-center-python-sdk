<!-- Generated file — do not edit; regenerated with the SDK. -->

# TrustedTokenIssuer — operations

Accessor: `client.trusted_token_issuer` · Source: `amazon_iam_identity_center/apis/trusted_token_issuer.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.trusted_token_issuer.create_trusted_token_issuer

- **Route**: `POST /#CreateTrustedTokenIssuer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_trusted_token_issuer(x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateTrustedTokenIssuerErrorBody]`
- **Error**: `CreateTrustedTokenIssuerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_trusted_token_issuer_api.py` |
| `CreateTrustedTokenIssuerErrorBody` | `amazon_iam_identity_center/errors/create_trusted_token_issuer_error.py` |

### client.trusted_token_issuer.delete_trusted_token_issuer

- **Route**: `POST /#DeleteTrustedTokenIssuer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_trusted_token_issuer(x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteTrustedTokenIssuerErrorBody]`
- **Error**: `DeleteTrustedTokenIssuerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteTrustedTokenIssuerOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_trusted_token_issuer.py` |
| `DeleteTrustedTokenIssuerErrorBody` | `amazon_iam_identity_center/errors/delete_trusted_token_issuer_error.py` |

### client.trusted_token_issuer.describe_trusted_token_issuer

- **Route**: `POST /#DescribeTrustedTokenIssuer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_trusted_token_issuer(x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeTrustedTokenIssuerErrorBody]`
- **Error**: `DescribeTrustedTokenIssuerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeTrustedTokenIssuerOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_trusted_token_issuer.py` |
| `DescribeTrustedTokenIssuerErrorBody` | `amazon_iam_identity_center/errors/describe_trusted_token_issuer_error.py` |

### client.trusted_token_issuer.list_trusted_token_issuers

- **Route**: `POST /#ListTrustedTokenIssuers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_trusted_token_issuers(x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListTrustedTokenIssuersErrorBody]`
- **Error**: `ListTrustedTokenIssuersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListTrustedTokenIssuersOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_trusted_token_issuers.py` |
| `ListTrustedTokenIssuersErrorBody` | `amazon_iam_identity_center/errors/list_trusted_token_issuers_error.py` |

### client.trusted_token_issuer.update_trusted_token_issuer

- **Route**: `POST /#UpdateTrustedTokenIssuer`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_trusted_token_issuer(x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateTrustedTokenIssuerErrorBody]`
- **Error**: `UpdateTrustedTokenIssuerErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateTrustedTokenIssuerOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_trusted_token_issuer.py` |
| `UpdateTrustedTokenIssuerErrorBody` | `amazon_iam_identity_center/errors/update_trusted_token_issuer_error.py` |

