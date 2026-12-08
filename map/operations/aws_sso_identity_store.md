<!-- Generated file — do not edit; regenerated with the SDK. -->

# AwsSsoIdentityStore — operations

Accessor: `client.aws_sso_identity_store` · Source: `amazon_iam_identity_center/apis/aws_sso_identity_store.py` · 19 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.aws_sso_identity_store.create_group

- **Route**: `POST /#CreateGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def create_group(x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGroupOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_group.py` |
| `CreateGroupErrorBody` | `amazon_iam_identity_center/errors/create_group_error.py` |

### client.aws_sso_identity_store.create_group_membership

- **Route**: `POST /#CreateGroupMembership`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def create_group_membership(x_amz_target: XAmzTargetCreateGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGroupMembershipErrorBody]`
- **Error**: `CreateGroupMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateGroupMembershipOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_group_membership.py` |
| `CreateGroupMembershipErrorBody` | `amazon_iam_identity_center/errors/create_group_membership_error.py` |

### client.aws_sso_identity_store.create_user

- **Route**: `POST /#CreateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def create_user(x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreateUserOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_create_user.py` |
| `CreateUserErrorBody` | `amazon_iam_identity_center/errors/create_user_error.py` |

### client.aws_sso_identity_store.delete_group

- **Route**: `POST /#DeleteGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def delete_group(x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGroupOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_group.py` |
| `DeleteGroupErrorBody` | `amazon_iam_identity_center/errors/delete_group_error.py` |

### client.aws_sso_identity_store.delete_group_membership

- **Route**: `POST /#DeleteGroupMembership`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def delete_group_membership(x_amz_target: XAmzTargetDeleteGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGroupMembershipErrorBody]`
- **Error**: `DeleteGroupMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteGroupMembershipOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_group_membership.py` |
| `DeleteGroupMembershipErrorBody` | `amazon_iam_identity_center/errors/delete_group_membership_error.py` |

### client.aws_sso_identity_store.delete_user

- **Route**: `POST /#DeleteUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def delete_user(x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteUserOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_delete_user.py` |
| `DeleteUserErrorBody` | `amazon_iam_identity_center/errors/delete_user_error.py` |

### client.aws_sso_identity_store.describe_group

- **Route**: `POST /#DescribeGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def describe_group(x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGroupErrorBody]`
- **Error**: `DescribeGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGroupOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_group.py` |
| `DescribeGroupErrorBody` | `amazon_iam_identity_center/errors/describe_group_error.py` |

### client.aws_sso_identity_store.describe_group_membership

- **Route**: `POST /#DescribeGroupMembership`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def describe_group_membership(x_amz_target: XAmzTargetDescribeGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeGroupMembershipErrorBody]`
- **Error**: `DescribeGroupMembershipErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeGroupMembershipOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_group_membership.py` |
| `DescribeGroupMembershipErrorBody` | `amazon_iam_identity_center/errors/describe_group_membership_error.py` |

### client.aws_sso_identity_store.describe_user

- **Route**: `POST /#DescribeUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def describe_user(x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeUserErrorBody]`
- **Error**: `DescribeUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeUserOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_describe_user.py` |
| `DescribeUserErrorBody` | `amazon_iam_identity_center/errors/describe_user_error.py` |

### client.aws_sso_identity_store.get_group_id

- **Route**: `POST /#GetGroupId`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def get_group_id(x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGroupIdErrorBody]`
- **Error**: `GetGroupIdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetGroupIdOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_group_id.py` |
| `GetGroupIdErrorBody` | `amazon_iam_identity_center/errors/get_group_id_error.py` |

### client.aws_sso_identity_store.get_group_membership_id

- **Route**: `POST /#GetGroupMembershipId`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def get_group_membership_id(x_amz_target: XAmzTargetGetGroupMembershipIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGroupMembershipIdErrorBody]`
- **Error**: `GetGroupMembershipIdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetGroupMembershipIdOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_group_membership_id.py` |
| `GetGroupMembershipIdErrorBody` | `amazon_iam_identity_center/errors/get_group_membership_id_error.py` |

### client.aws_sso_identity_store.get_user_id

- **Route**: `POST /#GetUserId`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def get_user_id(x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserIdErrorBody]`
- **Error**: `GetUserIdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetUserIdOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_get_user_id.py` |
| `GetUserIdErrorBody` | `amazon_iam_identity_center/errors/get_user_id_error.py` |

### client.aws_sso_identity_store.is_member_in_groups

- **Route**: `POST /#IsMemberInGroups`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def is_member_in_groups(x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, IsMemberInGroupsErrorBody]`
- **Error**: `IsMemberInGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_aws_sso_identity_store_api.py` |
| `IsMemberInGroupsErrorBody` | `amazon_iam_identity_center/errors/is_member_in_groups_error.py` |

### client.aws_sso_identity_store.list_group_memberships

- **Route**: `POST /#ListGroupMemberships`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def list_group_memberships(x_amz_target: XAmzTargetListGroupMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupMembershipsErrorBody]`
- **Error**: `ListGroupMembershipsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGroupMembershipsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_group_memberships.py` |
| `ListGroupMembershipsErrorBody` | `amazon_iam_identity_center/errors/list_group_memberships_error.py` |

### client.aws_sso_identity_store.list_group_memberships_for_member

- **Route**: `POST /#ListGroupMembershipsForMember`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def list_group_memberships_for_member(x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupMembershipsForMemberErrorBody]`
- **Error**: `ListGroupMembershipsForMemberErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGroupMembershipsForMemberOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_group_memberships_for_member.py` |
| `ListGroupMembershipsForMemberErrorBody` | `amazon_iam_identity_center/errors/list_group_memberships_for_member_error.py` |

### client.aws_sso_identity_store.list_groups

- **Route**: `POST /#ListGroups`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def list_groups(x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupsErrorBody]`
- **Error**: `ListGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListGroupsOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_groups.py` |
| `ListGroupsErrorBody` | `amazon_iam_identity_center/errors/list_groups_error.py` |

### client.aws_sso_identity_store.list_users

- **Route**: `POST /#ListUsers`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def list_users(x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUsersErrorBody]`
- **Error**: `ListUsersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, 404, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListUsersOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_list_users.py` |
| `ListUsersErrorBody` | `amazon_iam_identity_center/errors/list_users_error.py` |

### client.aws_sso_identity_store.update_group

- **Route**: `POST /#UpdateGroup`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def update_group(x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGroupErrorBody]`
- **Error**: `UpdateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateGroupOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_group.py` |
| `UpdateGroupErrorBody` | `amazon_iam_identity_center/errors/update_group_error.py` |

### client.aws_sso_identity_store.update_user

- **Route**: `POST /#UpdateUser`
- **Auth**: `sigv4`
- **Server**: `default_aws_single_sign_on_aws_sso_identity_store_api`
- **Signature**: `def update_user(x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserErrorBody]`
- **Error**: `UpdateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 402, 403, 404, 409, 429, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateUserOrStr` | `amazon_iam_identity_center/models/enums/x_amz_target_update_user.py` |
| `UpdateUserErrorBody` | `amazon_iam_identity_center/errors/update_user_error.py` |

