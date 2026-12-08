<!-- Generated file — do not edit; regenerated with the SDK. -->

# ApplicationAuthenticationMethod — operations

Accessor: `client.application_authentication_method` · Source: `amazon_iam_identity_center/apis/application_authentication_method.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.application_authentication_method.delete_application_authentication_method

- **Route**: `POST /#DeleteApplicationAuthenticationMethod`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application_authentication_method(x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteApplicationAuthenticationMethodErrorBody]`
- **Error**: `DeleteApplicationAuthenticationMethodErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteApplicationAuthenticationMethodOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_application_authentication_method.py` |
| `DeleteApplicationAuthenticationMethodErrorBody` | `amazon_iam_identity_center/errors/delete_application_authentication_method_error.py` |

### client.application_authentication_method.get_application_authentication_method

- **Route**: `POST /#GetApplicationAuthenticationMethod`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application_authentication_method(x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetApplicationAuthenticationMethodErrorBody]`
- **Error**: `GetApplicationAuthenticationMethodErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetApplicationAuthenticationMethodOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_application_authentication_method.py` |
| `GetApplicationAuthenticationMethodErrorBody` | `amazon_iam_identity_center/errors/get_application_authentication_method_error.py` |

### client.application_authentication_method.list_application_authentication_methods

- **Route**: `POST /#ListApplicationAuthenticationMethods`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_application_authentication_methods(x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListApplicationAuthenticationMethodsErrorBody]`
- **Error**: `ListApplicationAuthenticationMethodsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListApplicationAuthenticationMethodsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_application_authentication_methods.py` |
| `ListApplicationAuthenticationMethodsErrorBody` | `amazon_iam_identity_center/errors/list_application_authentication_methods_error.py` |

### client.application_authentication_method.put_application_authentication_method

- **Route**: `POST /#PutApplicationAuthenticationMethod`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_application_authentication_method(x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutApplicationAuthenticationMethodErrorBody]`
- **Error**: `PutApplicationAuthenticationMethodErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_authentication_method_api.py` |
| `PutApplicationAuthenticationMethodErrorBody` | `amazon_iam_identity_center/errors/put_application_authentication_method_error.py` |

