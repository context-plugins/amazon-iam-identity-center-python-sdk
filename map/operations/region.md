<!-- Generated file — do not edit; regenerated with the SDK. -->

# Region — operations

Accessor: `client.region` · Source: `amazon_iam_identity_center/apis/region.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.region.add_region

- **Route**: `POST /#AddRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_region(x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddRegionErrorBody]`
- **Error**: `AddRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnRegionApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_region_api.py` |
| `AddRegionErrorBody` | `amazon_iam_identity_center/errors/add_region_error.py` |

### client.region.describe_region

- **Route**: `POST /#DescribeRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def describe_region(x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeRegionErrorBody]`
- **Error**: `DescribeRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeRegionOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_region.py` |
| `DescribeRegionErrorBody` | `amazon_iam_identity_center/errors/describe_region_error.py` |

### client.region.list_regions

- **Route**: `POST /#ListRegions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_regions(x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRegionsErrorBody]`
- **Error**: `ListRegionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListRegionsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_regions.py` |
| `ListRegionsErrorBody` | `amazon_iam_identity_center/errors/list_regions_error.py` |

### client.region.remove_region

- **Route**: `POST /#RemoveRegion`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_region(x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveRegionErrorBody]`
- **Error**: `RemoveRegionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveRegionOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_remove_region.py` |
| `RemoveRegionErrorBody` | `amazon_iam_identity_center/errors/remove_region_error.py` |

