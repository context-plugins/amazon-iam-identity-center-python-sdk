# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonIamIdentityCenterClient](amazon_iam_identity_center/client.py)

## ApplicationApi

> Source: [ApplicationApi](amazon_iam_identity_center/apis/application_api.py)

<details>
<summary><code>def create_application(x_amz_target: XAmzTargetAwsSingleSignOnApplicationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an OAuth 2.0 customer managed application in IAM Identity Center for the given application provider. This API does not support creating SAML 2.0 customer managed applications or Amazon Web Services managed applications. To learn how to create an Amazon Web Services managed application, see the application user guide. You can create a SAML 2.0 customer managed application in the Amazon Web Services Management Console only. See Setting up customer managed SAML 2.0 applications. For more information on these application types, see Amazon Web Services managed applications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_api.create_application(
        XAmzTargetAwsSingleSignOnApplicationApi.SWB_EXTERNAL_SERVICE_CREATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

**Async**

```python
try:
    await async_client.application_api.create_application(
        XAmzTargetAwsSingleSignOnApplicationApi.SWB_EXTERNAL_SERVICE_CREATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnApplicationApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateApplicationErrorBody](amazon_iam_identity_center/errors/create_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(x_amz_target: XAmzTargetDeleteApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the association with the application. The connected service resource still exists.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_api.delete_application(XAmzTargetDeleteApplication.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

**Async**

```python
try:
    await async_client.application_api.delete_application(
        XAmzTargetDeleteApplication.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteApplicationErrorBody](amazon_iam_identity_center/errors/delete_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_application(x_amz_target: XAmzTargetDescribeApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the details of an application associated with an instance of IAM Identity Center.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_api.describe_application(XAmzTargetDescribeApplication.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationErrorBody
```

**Async**

```python
try:
    await async_client.application_api.describe_application(
        XAmzTargetDescribeApplication.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApplicationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeApplicationErrorBody](amazon_iam_identity_center/errors/describe_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(x_amz_target: XAmzTargetListApplicationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all applications associated with the instance of IAM Identity Center. When listing applications for an organization instance in the management account, member accounts must use the applicationAccount parameter to filter the list to only applications created from that account. When listing applications for an account instance in the same member account, a filter is not required.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_api.list_applications(XAmzTargetListApplications.SWB_EXTERNAL_SERVICE_LIST_APPLICATIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

**Async**

```python
try:
    await async_client.application_api.list_applications(
        XAmzTargetListApplications.SWB_EXTERNAL_SERVICE_LIST_APPLICATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_applications.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationsErrorBody](amazon_iam_identity_center/errors/list_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(x_amz_target: XAmzTargetUpdateApplicationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates application properties.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_api.update_application(XAmzTargetUpdateApplication.SWB_EXTERNAL_SERVICE_UPDATE_APPLICATION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

**Async**

```python
try:
    await async_client.application_api.update_application(
        XAmzTargetUpdateApplication.SWB_EXTERNAL_SERVICE_UPDATE_APPLICATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateApplicationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_application.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateApplicationErrorBody](amazon_iam_identity_center/errors/update_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ApplicationAccessScope

> Source: [ApplicationAccessScope](amazon_iam_identity_center/apis/application_access_scope.py)

<details>
<summary><code>def delete_application_access_scope(x_amz_target: XAmzTargetDeleteApplicationAccessScopeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an IAM Identity Center access scope from an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_access_scope.delete_application_access_scope(
        XAmzTargetDeleteApplicationAccessScope.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAccessScopeErrorBody
```

**Async**

```python
try:
    await async_client.application_access_scope.delete_application_access_scope(
        XAmzTargetDeleteApplicationAccessScope.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAccessScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationAccessScopeOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_application_access_scope.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteApplicationAccessScopeErrorBody](amazon_iam_identity_center/errors/delete_application_access_scope_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_access_scope(x_amz_target: XAmzTargetGetApplicationAccessScopeOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the authorized targets for an IAM Identity Center access scope for an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_access_scope.get_application_access_scope(
        XAmzTargetGetApplicationAccessScope.SWB_EXTERNAL_SERVICE_GET_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAccessScopeErrorBody
```

**Async**

```python
try:
    await async_client.application_access_scope.get_application_access_scope(
        XAmzTargetGetApplicationAccessScope.SWB_EXTERNAL_SERVICE_GET_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAccessScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationAccessScopeOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_application_access_scope.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetApplicationAccessScopeErrorBody](amazon_iam_identity_center/errors/get_application_access_scope_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_access_scopes(x_amz_target: XAmzTargetListApplicationAccessScopesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the access scopes and authorized targets associated with an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_access_scope.list_application_access_scopes(
        XAmzTargetListApplicationAccessScopes.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ACCESS_SCOPES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAccessScopesErrorBody
```

**Async**

```python
try:
    await async_client.application_access_scope.list_application_access_scopes(
        XAmzTargetListApplicationAccessScopes.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ACCESS_SCOPES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAccessScopesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationAccessScopesOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_access_scopes.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationAccessScopesErrorBody](amazon_iam_identity_center/errors/list_application_access_scopes_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_application_access_scope(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates the list of authorized targets for an IAM Identity Center access scope for an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_access_scope.put_application_access_scope(
        XAmzTarget.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAccessScopeErrorBody
```

**Async**

```python
try:
    await async_client.application_access_scope.put_application_access_scope(
        XAmzTarget.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ACCESS_SCOPE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAccessScopeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_iam_identity_center/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutApplicationAccessScopeErrorBody](amazon_iam_identity_center/errors/put_application_access_scope_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ApplicationAssignmentApi

> Source: [ApplicationAssignmentApi](amazon_iam_identity_center/apis/application_assignment_api.py)

<details>
<summary><code>def create_application_assignment(x_amz_target: XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Grant application access to a user or group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_assignment_api.create_application_assignment(
        XAmzTargetAwsSingleSignOnApplicationAssignmentApi.SWB_EXTERNAL_SERVICE_CREATE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationAssignmentErrorBody
```

**Async**

```python
try:
    await async_client.application_assignment_api.create_application_assignment(
        XAmzTargetAwsSingleSignOnApplicationAssignmentApi.SWB_EXTERNAL_SERVICE_CREATE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationAssignmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnApplicationAssignmentApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_assignment_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateApplicationAssignmentErrorBody](amazon_iam_identity_center/errors/create_application_assignment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application_assignment(x_amz_target: XAmzTargetDeleteApplicationAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revoke application access to an application by deleting application assignments for a user or group.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_assignment_api.delete_application_assignment(
        XAmzTargetDeleteApplicationAssignment.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAssignmentErrorBody
```

**Async**

```python
try:
    await async_client.application_assignment_api.delete_application_assignment(
        XAmzTargetDeleteApplicationAssignment.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAssignmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationAssignmentOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_application_assignment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteApplicationAssignmentErrorBody](amazon_iam_identity_center/errors/delete_application_assignment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_application_assignment(x_amz_target: XAmzTargetDescribeApplicationAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a direct assignment of a user or group to an application. If the user doesn’t have a direct assignment to the application, the user may still have access to the application through a group. Therefore, don’t use this API to test access to an application for a user. Instead use ListApplicationAssignmentsForPrincipal.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_assignment_api.describe_application_assignment(
        XAmzTargetDescribeApplicationAssignment.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationAssignmentErrorBody
```

**Async**

```python
try:
    await async_client.application_assignment_api.describe_application_assignment(
        XAmzTargetDescribeApplicationAssignment.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationAssignmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApplicationAssignmentOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_application_assignment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeApplicationAssignmentErrorBody](amazon_iam_identity_center/errors/describe_application_assignment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_assignments(x_amz_target: XAmzTargetListApplicationAssignmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon Web Services account users that are assigned to an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_assignment_api.list_application_assignments(
        XAmzTargetListApplicationAssignments.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAssignmentsErrorBody
```

**Async**

```python
try:
    await async_client.application_assignment_api.list_application_assignments(
        XAmzTargetListApplicationAssignments.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAssignmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationAssignmentsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_assignments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationAssignmentsErrorBody](amazon_iam_identity_center/errors/list_application_assignments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_assignments_for_principal(x_amz_target: XAmzTargetListApplicationAssignmentsForPrincipalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the applications to which a specified principal is assigned. You must provide a filter when calling this action from a member account against your organization instance of IAM Identity Center. A filter is not required when called from the management account against an organization instance of IAM Identity Center, or from a member account against an account instance of IAM Identity Center in the same account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_assignment_api.list_application_assignments_for_principal(
        XAmzTargetListApplicationAssignmentsForPrincipal.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS_FOR_PRINCIPAL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAssignmentsForPrincipalErrorBody
```

**Async**

```python
try:
    await async_client.application_assignment_api.list_application_assignments_for_principal(
        XAmzTargetListApplicationAssignmentsForPrincipal.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_ASSIGNMENTS_FOR_PRINCIPAL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAssignmentsForPrincipalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationAssignmentsForPrincipalOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_assignments_for_principal.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationAssignmentsForPrincipalErrorBody](amazon_iam_identity_center/errors/list_application_assignments_for_principal_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ApplicationAuthenticationMethod

> Source: [ApplicationAuthenticationMethod](amazon_iam_identity_center/apis/application_authentication_method.py)

<details>
<summary><code>def delete_application_authentication_method(x_amz_target: XAmzTargetDeleteApplicationAuthenticationMethodOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an authentication method from an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_authentication_method.delete_application_authentication_method(
        XAmzTargetDeleteApplicationAuthenticationMethod.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_AUTHENTICATION_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAuthenticationMethodErrorBody
```

**Async**

```python
try:
    await async_client.application_authentication_method.delete_application_authentication_method(
        XAmzTargetDeleteApplicationAuthenticationMethod.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_AUTHENTICATION_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationAuthenticationMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationAuthenticationMethodOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_application_authentication_method.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteApplicationAuthenticationMethodErrorBody](amazon_iam_identity_center/errors/delete_application_authentication_method_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_authentication_method(x_amz_target: XAmzTargetGetApplicationAuthenticationMethodOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an authentication method used by an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_authentication_method.get_application_authentication_method(
        XAmzTargetGetApplicationAuthenticationMethod.SWB_EXTERNAL_SERVICE_GET_APPLICATION_AUTHENTICATION_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAuthenticationMethodErrorBody
```

**Async**

```python
try:
    await async_client.application_authentication_method.get_application_authentication_method(
        XAmzTargetGetApplicationAuthenticationMethod.SWB_EXTERNAL_SERVICE_GET_APPLICATION_AUTHENTICATION_METHOD
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAuthenticationMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationAuthenticationMethodOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_application_authentication_method.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetApplicationAuthenticationMethodErrorBody](amazon_iam_identity_center/errors/get_application_authentication_method_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_authentication_methods(x_amz_target: XAmzTargetListApplicationAuthenticationMethodsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all of the authentication methods supported by the specified application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_authentication_method.list_application_authentication_methods(
        XAmzTargetListApplicationAuthenticationMethods.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_AUTHENTICATION_METHODS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAuthenticationMethodsErrorBody
```

**Async**

```python
try:
    await async_client.application_authentication_method.list_application_authentication_methods(
        XAmzTargetListApplicationAuthenticationMethods.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_AUTHENTICATION_METHODS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationAuthenticationMethodsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationAuthenticationMethodsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_authentication_methods.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationAuthenticationMethodsErrorBody](amazon_iam_identity_center/errors/list_application_authentication_methods_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_application_authentication_method(x_amz_target: XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds or updates an authentication method for an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_authentication_method.put_application_authentication_method(
        XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_AUTHENTICATION_METHOD,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAuthenticationMethodErrorBody
```

**Async**

```python
try:
    await async_client.application_authentication_method.put_application_authentication_method(
        XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApi.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_AUTHENTICATION_METHOD,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAuthenticationMethodErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnApplicationAuthenticationMethodApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_authentication_method_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutApplicationAuthenticationMethodErrorBody](amazon_iam_identity_center/errors/put_application_authentication_method_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ApplicationGrant

> Source: [ApplicationGrant](amazon_iam_identity_center/apis/application_grant.py)

<details>
<summary><code>def delete_application_grant(x_amz_target: XAmzTargetDeleteApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a grant from an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_grant.delete_application_grant(
        XAmzTargetDeleteApplicationGrant.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationGrantErrorBody
```

**Async**

```python
try:
    await async_client.application_grant.delete_application_grant(
        XAmzTargetDeleteApplicationGrant.SWB_EXTERNAL_SERVICE_DELETE_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteApplicationGrantOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_application_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteApplicationGrantErrorBody](amazon_iam_identity_center/errors/delete_application_grant_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_grant(x_amz_target: XAmzTargetGetApplicationGrantOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about an application grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_grant.get_application_grant(
        XAmzTargetGetApplicationGrant.SWB_EXTERNAL_SERVICE_GET_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationGrantErrorBody
```

**Async**

```python
try:
    await async_client.application_grant.get_application_grant(
        XAmzTargetGetApplicationGrant.SWB_EXTERNAL_SERVICE_GET_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationGrantOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_application_grant.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetApplicationGrantErrorBody](amazon_iam_identity_center/errors/get_application_grant_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_grants(x_amz_target: XAmzTargetListApplicationGrantsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

List the grants associated with an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_grant.list_application_grants(
        XAmzTargetListApplicationGrants.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_GRANTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationGrantsErrorBody
```

**Async**

```python
try:
    await async_client.application_grant.list_application_grants(
        XAmzTargetListApplicationGrants.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_GRANTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationGrantsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_grants.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationGrantsErrorBody](amazon_iam_identity_center/errors/list_application_grants_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_application_grant(x_amz_target: XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a configuration for an application to use grants. Conceptually grants are authorization to request actions related to tokens. This configuration will be used when parties are requesting and receiving tokens during the trusted identity propagation process. For more information on the IAM Identity Center supported grant workflows, see SAML 2.0 and OAuth 2.0. A grant is created between your applications and Identity Center instance which enables an application to use specified mechanisms to obtain tokens. These tokens are used by your applications to gain access to Amazon Web Services resources on behalf of users. The following elements are within these exchanges: Requester - The application requesting access to Amazon Web Services resources. Subject - Typically the user that is requesting access to Amazon Web Services resources. Grant - Conceptually, a grant is authorization to access Amazon Web Services resources. These grants authorize token generation for authenticating access to the requester and for the request to make requests on behalf of the subjects. There are four types of grants: AuthorizationCode - Allows an application to request authorization through a series of

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.application_grant.put_application_grant(
        XAmzTargetAwsSingleSignOnApplicationGrantApi.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationGrantErrorBody
```

**Async**

```python
try:
    await async_client.application_grant.put_application_grant(
        XAmzTargetAwsSingleSignOnApplicationGrantApi.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_GRANT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnApplicationGrantApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_application_grant_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutApplicationGrantErrorBody](amazon_iam_identity_center/errors/put_application_grant_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AwsSingleSignOnAdmin

> Source: [AwsSingleSignOnAdmin](amazon_iam_identity_center/apis/aws_single_sign_on_admin.py)

<details>
<summary><code>def attach_customer_managed_policy_reference_to_permission_set(x_amz_target: XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches the specified customer managed policy to the specified PermissionSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.attach_customer_managed_policy_reference_to_permission_set(
        XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi.SWB_EXTERNAL_SERVICE_ATTACH_CUSTOMER_MANAGED_POLICY_REFERENCE_TO_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.attach_customer_managed_policy_reference_to_permission_set(
        XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApi.SWB_EXTERNAL_SERVICE_ATTACH_CUSTOMER_MANAGED_POLICY_REFERENCE_TO_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnAwsSingleSignOnAdminApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_aws_single_sign_on_admin_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[AttachCustomerManagedPolicyReferenceToPermissionSetErrorBody](amazon_iam_identity_center/errors/attach_customer_managed_policy_reference_to_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def attach_managed_policy_to_permission_set(x_amz_target: XAmzTargetAttachManagedPolicyToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches an Amazon Web Services managed policy ARN to a permission set. If the permission set is already referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this operation. Calling ProvisionPermissionSet applies the corresponding IAM policy updates to all assigned accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.attach_managed_policy_to_permission_set(
        XAmzTargetAttachManagedPolicyToPermissionSet.SWB_EXTERNAL_SERVICE_ATTACH_MANAGED_POLICY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachManagedPolicyToPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.attach_managed_policy_to_permission_set(
        XAmzTargetAttachManagedPolicyToPermissionSet.SWB_EXTERNAL_SERVICE_ATTACH_MANAGED_POLICY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AttachManagedPolicyToPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAttachManagedPolicyToPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_attach_managed_policy_to_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[AttachManagedPolicyToPermissionSetErrorBody](amazon_iam_identity_center/errors/attach_managed_policy_to_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_account_assignment(x_amz_target: XAmzTargetCreateAccountAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns access to a principal for a specified Amazon Web Services account using a specified permission set. The term principal here refers to a user or group that is defined in IAM Identity Center. As part of a successful CreateAccountAssignment call, the specified permission set will automatically be provisioned to the account in the form of an IAM policy. That policy is attached to the IAM role created in IAM Identity Center. If the permission set is subsequently updated, the corresponding IAM policies attached to roles in your accounts will not be updated automatically. In this case, you must call ProvisionPermissionSet to make these updates. After a successful response, call DescribeAccountAssignmentCreationStatus to describe the status of an assignment creation request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.create_account_assignment(
        XAmzTargetCreateAccountAssignment.SWB_EXTERNAL_SERVICE_CREATE_ACCOUNT_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccountAssignmentErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.create_account_assignment(
        XAmzTargetCreateAccountAssignment.SWB_EXTERNAL_SERVICE_CREATE_ACCOUNT_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateAccountAssignmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateAccountAssignmentOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_account_assignment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateAccountAssignmentErrorBody](amazon_iam_identity_center/errors/create_account_assignment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Enables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance. You can also specify new attributes to add to your ABAC configuration during the enabling process. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide. After a successful response, call DescribeInstanceAccessControlAttributeConfiguration to validate that InstanceAccessControlAttributeConfiguration was created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.create_instance_access_control_attribute_configuration(
        XAmzTargetCreateInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_CREATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceAccessControlAttributeConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.create_instance_access_control_attribute_configuration(
        XAmzTargetCreateInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_CREATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceAccessControlAttributeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateInstanceAccessControlAttributeConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_instance_access_control_attribute_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateInstanceAccessControlAttributeConfigurationErrorBody](amazon_iam_identity_center/errors/create_instance_access_control_attribute_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_permission_set(x_amz_target: XAmzTargetCreatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a permission set within a specified IAM Identity Center instance. To grant users and groups access to Amazon Web Services account resources, use CreateAccountAssignment .

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.create_permission_set(
        XAmzTargetCreatePermissionSet.SWB_EXTERNAL_SERVICE_CREATE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.create_permission_set(
        XAmzTargetCreatePermissionSet.SWB_EXTERNAL_SERVICE_CREATE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreatePermissionSetErrorBody](amazon_iam_identity_center/errors/create_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_assignment(x_amz_target: XAmzTargetDeleteAccountAssignmentOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a principal's access from a specified Amazon Web Services account using a specified permission set. After a successful response, call DescribeAccountAssignmentDeletionStatus to describe the status of an assignment deletion request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.delete_account_assignment(
        XAmzTargetDeleteAccountAssignment.SWB_EXTERNAL_SERVICE_DELETE_ACCOUNT_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccountAssignmentErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.delete_account_assignment(
        XAmzTargetDeleteAccountAssignment.SWB_EXTERNAL_SERVICE_DELETE_ACCOUNT_ASSIGNMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteAccountAssignmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteAccountAssignmentOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_account_assignment.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteAccountAssignmentErrorBody](amazon_iam_identity_center/errors/delete_account_assignment_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_inline_policy_from_permission_set(x_amz_target: XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the inline policy from a specified permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.delete_inline_policy_from_permission_set(
        XAmzTargetDeleteInlinePolicyFromPermissionSet.SWB_EXTERNAL_SERVICE_DELETE_INLINE_POLICY_FROM_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInlinePolicyFromPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.delete_inline_policy_from_permission_set(
        XAmzTargetDeleteInlinePolicyFromPermissionSet.SWB_EXTERNAL_SERVICE_DELETE_INLINE_POLICY_FROM_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInlinePolicyFromPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInlinePolicyFromPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_inline_policy_from_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteInlinePolicyFromPermissionSetErrorBody](amazon_iam_identity_center/errors/delete_inline_policy_from_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disables the attributes-based access control (ABAC) feature for the specified IAM Identity Center instance and deletes all of the attribute mappings that have been configured. Once deleted, any attributes that are received from an identity source and any custom attributes you have previously configured will not be passed. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.delete_instance_access_control_attribute_configuration(
        XAmzTargetDeleteInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_DELETE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceAccessControlAttributeConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.delete_instance_access_control_attribute_configuration(
        XAmzTargetDeleteInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_DELETE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceAccessControlAttributeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceAccessControlAttributeConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_instance_access_control_attribute_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteInstanceAccessControlAttributeConfigurationErrorBody](amazon_iam_identity_center/errors/delete_instance_access_control_attribute_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_permission_set(x_amz_target: XAmzTargetDeletePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.delete_permission_set(
        XAmzTargetDeletePermissionSet.SWB_EXTERNAL_SERVICE_DELETE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.delete_permission_set(
        XAmzTargetDeletePermissionSet.SWB_EXTERNAL_SERVICE_DELETE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeletePermissionSetErrorBody](amazon_iam_identity_center/errors/delete_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_permissions_boundary_from_permission_set(x_amz_target: XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the permissions boundary from a specified PermissionSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.delete_permissions_boundary_from_permission_set(
        XAmzTargetDeletePermissionsBoundaryFromPermissionSet.SWB_EXTERNAL_SERVICE_DELETE_PERMISSIONS_BOUNDARY_FROM_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePermissionsBoundaryFromPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.delete_permissions_boundary_from_permission_set(
        XAmzTargetDeletePermissionsBoundaryFromPermissionSet.SWB_EXTERNAL_SERVICE_DELETE_PERMISSIONS_BOUNDARY_FROM_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeletePermissionsBoundaryFromPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeletePermissionsBoundaryFromPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_permissions_boundary_from_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeletePermissionsBoundaryFromPermissionSetErrorBody](amazon_iam_identity_center/errors/delete_permissions_boundary_from_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_assignment_creation_status(x_amz_target: XAmzTargetDescribeAccountAssignmentCreationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the status of the assignment creation request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.describe_account_assignment_creation_status(
        XAmzTargetDescribeAccountAssignmentCreationStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_CREATION_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAccountAssignmentCreationStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.describe_account_assignment_creation_status(
        XAmzTargetDescribeAccountAssignmentCreationStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_CREATION_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAccountAssignmentCreationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAccountAssignmentCreationStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_account_assignment_creation_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeAccountAssignmentCreationStatusErrorBody](amazon_iam_identity_center/errors/describe_account_assignment_creation_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_account_assignment_deletion_status(x_amz_target: XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the status of the assignment deletion request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.describe_account_assignment_deletion_status(
        XAmzTargetDescribeAccountAssignmentDeletionStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_DELETION_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAccountAssignmentDeletionStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.describe_account_assignment_deletion_status(
        XAmzTargetDescribeAccountAssignmentDeletionStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_ACCOUNT_ASSIGNMENT_DELETION_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeAccountAssignmentDeletionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeAccountAssignmentDeletionStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_account_assignment_deletion_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeAccountAssignmentDeletionStatusErrorBody](amazon_iam_identity_center/errors/describe_account_assignment_deletion_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the list of IAM Identity Center identity store attributes that have been configured to work with attributes-based access control (ABAC) for the specified IAM Identity Center instance. This will not return attributes configured and sent by an external identity provider. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.describe_instance_access_control_attribute_configuration(
        XAmzTargetDescribeInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceAccessControlAttributeConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.describe_instance_access_control_attribute_configuration(
        XAmzTargetDescribeInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceAccessControlAttributeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInstanceAccessControlAttributeConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_instance_access_control_attribute_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeInstanceAccessControlAttributeConfigurationErrorBody](amazon_iam_identity_center/errors/describe_instance_access_control_attribute_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_permission_set(x_amz_target: XAmzTargetDescribePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of the permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.describe_permission_set(
        XAmzTargetDescribePermissionSet.SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.describe_permission_set(
        XAmzTargetDescribePermissionSet.SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribePermissionSetErrorBody](amazon_iam_identity_center/errors/describe_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_permission_set_provisioning_status(x_amz_target: XAmzTargetDescribePermissionSetProvisioningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the status for the given permission set provisioning request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.describe_permission_set_provisioning_status(
        XAmzTargetDescribePermissionSetProvisioningStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET_PROVISIONING_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePermissionSetProvisioningStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.describe_permission_set_provisioning_status(
        XAmzTargetDescribePermissionSetProvisioningStatus.SWB_EXTERNAL_SERVICE_DESCRIBE_PERMISSION_SET_PROVISIONING_STATUS,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePermissionSetProvisioningStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePermissionSetProvisioningStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_permission_set_provisioning_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribePermissionSetProvisioningStatusErrorBody](amazon_iam_identity_center/errors/describe_permission_set_provisioning_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_customer_managed_policy_reference_from_permission_set(x_amz_target: XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches the specified customer managed policy from the specified PermissionSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.detach_customer_managed_policy_reference_from_permission_set(
        XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet.SWB_EXTERNAL_SERVICE_DETACH_CUSTOMER_MANAGED_POLICY_REFERENCE_FROM_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.detach_customer_managed_policy_reference_from_permission_set(
        XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSet.SWB_EXTERNAL_SERVICE_DETACH_CUSTOMER_MANAGED_POLICY_REFERENCE_FROM_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachCustomerManagedPolicyReferenceFromPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_detach_customer_managed_policy_reference_from_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DetachCustomerManagedPolicyReferenceFromPermissionSetErrorBody](amazon_iam_identity_center/errors/detach_customer_managed_policy_reference_from_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def detach_managed_policy_from_permission_set(x_amz_target: XAmzTargetDetachManagedPolicyFromPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Detaches the attached Amazon Web Services managed policy ARN from the specified permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.detach_managed_policy_from_permission_set(
        XAmzTargetDetachManagedPolicyFromPermissionSet.SWB_EXTERNAL_SERVICE_DETACH_MANAGED_POLICY_FROM_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachManagedPolicyFromPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.detach_managed_policy_from_permission_set(
        XAmzTargetDetachManagedPolicyFromPermissionSet.SWB_EXTERNAL_SERVICE_DETACH_MANAGED_POLICY_FROM_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DetachManagedPolicyFromPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDetachManagedPolicyFromPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_detach_managed_policy_from_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DetachManagedPolicyFromPermissionSetErrorBody](amazon_iam_identity_center/errors/detach_managed_policy_from_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_inline_policy_for_permission_set(x_amz_target: XAmzTargetGetInlinePolicyForPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains the inline policy assigned to the permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.get_inline_policy_for_permission_set(
        XAmzTargetGetInlinePolicyForPermissionSet.SWB_EXTERNAL_SERVICE_GET_INLINE_POLICY_FOR_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInlinePolicyForPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.get_inline_policy_for_permission_set(
        XAmzTargetGetInlinePolicyForPermissionSet.SWB_EXTERNAL_SERVICE_GET_INLINE_POLICY_FOR_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetInlinePolicyForPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetInlinePolicyForPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_inline_policy_for_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetInlinePolicyForPermissionSetErrorBody](amazon_iam_identity_center/errors/get_inline_policy_for_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_permissions_boundary_for_permission_set(x_amz_target: XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Obtains the permissions boundary for a specified PermissionSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.get_permissions_boundary_for_permission_set(
        XAmzTargetGetPermissionsBoundaryForPermissionSet.SWB_EXTERNAL_SERVICE_GET_PERMISSIONS_BOUNDARY_FOR_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPermissionsBoundaryForPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.get_permissions_boundary_for_permission_set(
        XAmzTargetGetPermissionsBoundaryForPermissionSet.SWB_EXTERNAL_SERVICE_GET_PERMISSIONS_BOUNDARY_FOR_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPermissionsBoundaryForPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPermissionsBoundaryForPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_permissions_boundary_for_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetPermissionsBoundaryForPermissionSetErrorBody](amazon_iam_identity_center/errors/get_permissions_boundary_for_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_assignment_creation_status(x_amz_target: XAmzTargetListAccountAssignmentCreationStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the status of the Amazon Web Services account assignment creation requests for a specified IAM Identity Center instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_account_assignment_creation_status(
        XAmzTargetListAccountAssignmentCreationStatus.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_CREATION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentCreationStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_account_assignment_creation_status(
        XAmzTargetListAccountAssignmentCreationStatus.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_CREATION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentCreationStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountAssignmentCreationStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignment_creation_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountAssignmentCreationStatusErrorBody](amazon_iam_identity_center/errors/list_account_assignment_creation_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_assignment_deletion_status(x_amz_target: XAmzTargetListAccountAssignmentDeletionStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the status of the Amazon Web Services account assignment deletion requests for a specified IAM Identity Center instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_account_assignment_deletion_status(
        XAmzTargetListAccountAssignmentDeletionStatus.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_DELETION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentDeletionStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_account_assignment_deletion_status(
        XAmzTargetListAccountAssignmentDeletionStatus.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENT_DELETION_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentDeletionStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountAssignmentDeletionStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignment_deletion_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountAssignmentDeletionStatusErrorBody](amazon_iam_identity_center/errors/list_account_assignment_deletion_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_assignments(x_amz_target: XAmzTargetListAccountAssignmentsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the assignee of the specified Amazon Web Services account with the specified permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_account_assignments(
        XAmzTargetListAccountAssignments.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentsErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_account_assignments(
        XAmzTargetListAccountAssignments.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountAssignmentsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignments.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountAssignmentsErrorBody](amazon_iam_identity_center/errors/list_account_assignments_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_accounts_for_provisioned_permission_set(x_amz_target: XAmzTargetListAccountsForProvisionedPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the Amazon Web Services accounts where the specified permission set is provisioned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_accounts_for_provisioned_permission_set(
        XAmzTargetListAccountsForProvisionedPermissionSet.SWB_EXTERNAL_SERVICE_LIST_ACCOUNTS_FOR_PROVISIONED_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountsForProvisionedPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_accounts_for_provisioned_permission_set(
        XAmzTargetListAccountsForProvisionedPermissionSet.SWB_EXTERNAL_SERVICE_LIST_ACCOUNTS_FOR_PROVISIONED_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountsForProvisionedPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountsForProvisionedPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_accounts_for_provisioned_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountsForProvisionedPermissionSetErrorBody](amazon_iam_identity_center/errors/list_accounts_for_provisioned_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_customer_managed_policy_references_in_permission_set(x_amz_target: XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all customer managed policies attached to a specified PermissionSet.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_customer_managed_policy_references_in_permission_set(
        XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet.SWB_EXTERNAL_SERVICE_LIST_CUSTOMER_MANAGED_POLICY_REFERENCES_IN_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomerManagedPolicyReferencesInPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_customer_managed_policy_references_in_permission_set(
        XAmzTargetListCustomerManagedPolicyReferencesInPermissionSet.SWB_EXTERNAL_SERVICE_LIST_CUSTOMER_MANAGED_POLICY_REFERENCES_IN_PERMISSION_SET,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListCustomerManagedPolicyReferencesInPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListCustomerManagedPolicyReferencesInPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_customer_managed_policy_references_in_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListCustomerManagedPolicyReferencesInPermissionSetErrorBody](amazon_iam_identity_center/errors/list_customer_managed_policy_references_in_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the details of the organization and account instances of IAM Identity Center that were created in or visible to the account calling this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_instances(XAmzTargetListInstances.SWB_EXTERNAL_SERVICE_LIST_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_instances(
        XAmzTargetListInstances.SWB_EXTERNAL_SERVICE_LIST_INSTANCES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstancesOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListInstancesErrorBody](amazon_iam_identity_center/errors/list_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_managed_policies_in_permission_set(x_amz_target: XAmzTargetListManagedPoliciesInPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the Amazon Web Services managed policy that is attached to a specified permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_managed_policies_in_permission_set(
        XAmzTargetListManagedPoliciesInPermissionSet.SWB_EXTERNAL_SERVICE_LIST_MANAGED_POLICIES_IN_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedPoliciesInPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_managed_policies_in_permission_set(
        XAmzTargetListManagedPoliciesInPermissionSet.SWB_EXTERNAL_SERVICE_LIST_MANAGED_POLICIES_IN_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedPoliciesInPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListManagedPoliciesInPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_managed_policies_in_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListManagedPoliciesInPermissionSetErrorBody](amazon_iam_identity_center/errors/list_managed_policies_in_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_permission_set_provisioning_status(x_amz_target: XAmzTargetListPermissionSetProvisioningStatusOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the status of the permission set provisioning requests for a specified IAM Identity Center instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_permission_set_provisioning_status(
        XAmzTargetListPermissionSetProvisioningStatus.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SET_PROVISIONING_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetProvisioningStatusErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_permission_set_provisioning_status(
        XAmzTargetListPermissionSetProvisioningStatus.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SET_PROVISIONING_STATUS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetProvisioningStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPermissionSetProvisioningStatusOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_permission_set_provisioning_status.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListPermissionSetProvisioningStatusErrorBody](amazon_iam_identity_center/errors/list_permission_set_provisioning_status_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_permission_sets(x_amz_target: XAmzTargetListPermissionSetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the PermissionSets in an IAM Identity Center instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_permission_sets(
        XAmzTargetListPermissionSets.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetsErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_permission_sets(
        XAmzTargetListPermissionSets.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPermissionSetsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_permission_sets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListPermissionSetsErrorBody](amazon_iam_identity_center/errors/list_permission_sets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_permission_sets_provisioned_to_account(x_amz_target: XAmzTargetListPermissionSetsProvisionedToAccountOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the permission sets that are provisioned to a specified Amazon Web Services account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_permission_sets_provisioned_to_account(
        XAmzTargetListPermissionSetsProvisionedToAccount.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS_PROVISIONED_TO_ACCOUNT,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetsProvisionedToAccountErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_permission_sets_provisioned_to_account(
        XAmzTargetListPermissionSetsProvisionedToAccount.SWB_EXTERNAL_SERVICE_LIST_PERMISSION_SETS_PROVISIONED_TO_ACCOUNT,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListPermissionSetsProvisionedToAccountErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListPermissionSetsProvisionedToAccountOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_permission_sets_provisioned_to_account.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListPermissionSetsProvisionedToAccountErrorBody](amazon_iam_identity_center/errors/list_permission_sets_provisioned_to_account_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(x_amz_target: XAmzTargetListTagsForResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags that are attached to a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.list_tags_for_resource(
        XAmzTargetListTagsForResource.SWB_EXTERNAL_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.list_tags_for_resource(
        XAmzTargetListTagsForResource.SWB_EXTERNAL_SERVICE_LIST_TAGS_FOR_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTagsForResourceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_tags_for_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_iam_identity_center/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def provision_permission_set(x_amz_target: XAmzTargetProvisionPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The process by which a specified permission set is provisioned to the specified target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.provision_permission_set(
        XAmzTargetProvisionPermissionSet.SWB_EXTERNAL_SERVICE_PROVISION_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ProvisionPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.provision_permission_set(
        XAmzTargetProvisionPermissionSet.SWB_EXTERNAL_SERVICE_PROVISION_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ProvisionPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetProvisionPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_provision_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ProvisionPermissionSetErrorBody](amazon_iam_identity_center/errors/provision_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_inline_policy_to_permission_set(x_amz_target: XAmzTargetPutInlinePolicyToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches an inline policy to a permission set. If the permission set is already referenced by one or more account assignments, you will need to call ProvisionPermissionSet after this action to apply the corresponding IAM policy updates to all assigned accounts.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.put_inline_policy_to_permission_set(
        XAmzTargetPutInlinePolicyToPermissionSet.SWB_EXTERNAL_SERVICE_PUT_INLINE_POLICY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutInlinePolicyToPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.put_inline_policy_to_permission_set(
        XAmzTargetPutInlinePolicyToPermissionSet.SWB_EXTERNAL_SERVICE_PUT_INLINE_POLICY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutInlinePolicyToPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutInlinePolicyToPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_put_inline_policy_to_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutInlinePolicyToPermissionSetErrorBody](amazon_iam_identity_center/errors/put_inline_policy_to_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_permissions_boundary_to_permission_set(x_amz_target: XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Attaches an Amazon Web Services managed or customer managed policy to the specified PermissionSet as a permissions boundary.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.put_permissions_boundary_to_permission_set(
        XAmzTargetPutPermissionsBoundaryToPermissionSet.SWB_EXTERNAL_SERVICE_PUT_PERMISSIONS_BOUNDARY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPermissionsBoundaryToPermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.put_permissions_boundary_to_permission_set(
        XAmzTargetPutPermissionsBoundaryToPermissionSet.SWB_EXTERNAL_SERVICE_PUT_PERMISSIONS_BOUNDARY_TO_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutPermissionsBoundaryToPermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutPermissionsBoundaryToPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_put_permissions_boundary_to_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutPermissionsBoundaryToPermissionSetErrorBody](amazon_iam_identity_center/errors/put_permissions_boundary_to_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(x_amz_target: XAmzTargetTagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates a set of tags with a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.tag_resource(XAmzTargetTagResource.SWB_EXTERNAL_SERVICE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.tag_resource(XAmzTargetTagResource.SWB_EXTERNAL_SERVICE_TAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTagResourceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_tag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_iam_identity_center/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(x_amz_target: XAmzTargetUntagResourceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates a set of tags from a specified resource.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.untag_resource(XAmzTargetUntagResource.SWB_EXTERNAL_SERVICE_UNTAG_RESOURCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.untag_resource(
        XAmzTargetUntagResource.SWB_EXTERNAL_SERVICE_UNTAG_RESOURCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUntagResourceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_untag_resource.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_iam_identity_center/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_instance_access_control_attribute_configuration(x_amz_target: XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the IAM Identity Center identity store attributes that you can use with the IAM Identity Center instance for attributes-based access control (ABAC). When using an external identity provider as an identity source, you can pass attributes through the SAML assertion as an alternative to configuring attributes from the IAM Identity Center identity store. If a SAML assertion passes any of these attributes, IAM Identity Center replaces the attribute value with the value from the IAM Identity Center identity store. For more information about ABAC, see Attribute-Based Access Control in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.update_instance_access_control_attribute_configuration(
        XAmzTargetUpdateInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceAccessControlAttributeConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.update_instance_access_control_attribute_configuration(
        XAmzTargetUpdateInstanceAccessControlAttributeConfiguration.SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE_ACCESS_CONTROL_ATTRIBUTE_CONFIGURATION,
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceAccessControlAttributeConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInstanceAccessControlAttributeConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_instance_access_control_attribute_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateInstanceAccessControlAttributeConfigurationErrorBody](amazon_iam_identity_center/errors/update_instance_access_control_attribute_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_permission_set(x_amz_target: XAmzTargetUpdatePermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing permission set.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_single_sign_on_admin.update_permission_set(
        XAmzTargetUpdatePermissionSet.SWB_EXTERNAL_SERVICE_UPDATE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePermissionSetErrorBody
```

**Async**

```python
try:
    await async_client.aws_single_sign_on_admin.update_permission_set(
        XAmzTargetUpdatePermissionSet.SWB_EXTERNAL_SERVICE_UPDATE_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdatePermissionSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdatePermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdatePermissionSetErrorBody](amazon_iam_identity_center/errors/update_permission_set_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AwsSsoIdentityStore

> Source: [AwsSsoIdentityStore](amazon_iam_identity_center/apis/aws_sso_identity_store.py)

<details>
<summary><code>def create_group(x_amz_target: XAmzTargetCreateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a group within the specified identity store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.create_group(XAmzTargetCreateGroup.AWS_IDENTITY_STORE_CREATE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.create_group(XAmzTargetCreateGroup.AWS_IDENTITY_STORE_CREATE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGroupOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateGroupErrorBody](amazon_iam_identity_center/errors/create_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_group_membership(x_amz_target: XAmzTargetCreateGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a relationship between a member and a group. The following identifiers must be specified: GroupId, IdentityStoreId, and MemberId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.create_group_membership(
        XAmzTargetCreateGroupMembership.AWS_IDENTITY_STORE_CREATE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupMembershipErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.create_group_membership(
        XAmzTargetCreateGroupMembership.AWS_IDENTITY_STORE_CREATE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateGroupMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateGroupMembershipOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_group_membership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateGroupMembershipErrorBody](amazon_iam_identity_center/errors/create_group_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_user(x_amz_target: XAmzTargetCreateUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a user within the specified identity store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.create_user(XAmzTargetCreateUser.AWS_IDENTITY_STORE_CREATE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUserErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.create_user(XAmzTargetCreateUser.AWS_IDENTITY_STORE_CREATE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreateUserOrStr](amazon_iam_identity_center/models/enums/x_amz_target_create_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateUserErrorBody](amazon_iam_identity_center/errors/create_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group(x_amz_target: XAmzTargetDeleteGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a group within an identity store given GroupId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.delete_group(XAmzTargetDeleteGroup.AWS_IDENTITY_STORE_DELETE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.delete_group(XAmzTargetDeleteGroup.AWS_IDENTITY_STORE_DELETE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGroupOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteGroupErrorBody](amazon_iam_identity_center/errors/delete_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_group_membership(x_amz_target: XAmzTargetDeleteGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Delete a membership within a group given MembershipId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.delete_group_membership(
        XAmzTargetDeleteGroupMembership.AWS_IDENTITY_STORE_DELETE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGroupMembershipErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.delete_group_membership(
        XAmzTargetDeleteGroupMembership.AWS_IDENTITY_STORE_DELETE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteGroupMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteGroupMembershipOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_group_membership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteGroupMembershipErrorBody](amazon_iam_identity_center/errors/delete_group_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_user(x_amz_target: XAmzTargetDeleteUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user within an identity store given UserId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.delete_user(XAmzTargetDeleteUser.AWS_IDENTITY_STORE_DELETE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.delete_user(XAmzTargetDeleteUser.AWS_IDENTITY_STORE_DELETE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteUserOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteUserErrorBody](amazon_iam_identity_center/errors/delete_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_group(x_amz_target: XAmzTargetDescribeGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the group metadata and attributes from GroupId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.describe_group(XAmzTargetDescribeGroup.AWS_IDENTITY_STORE_DESCRIBE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.describe_group(XAmzTargetDescribeGroup.AWS_IDENTITY_STORE_DESCRIBE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGroupOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeGroupErrorBody](amazon_iam_identity_center/errors/describe_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_group_membership(x_amz_target: XAmzTargetDescribeGroupMembershipOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves membership metadata and attributes from MembershipId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.describe_group_membership(
        XAmzTargetDescribeGroupMembership.AWS_IDENTITY_STORE_DESCRIBE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGroupMembershipErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.describe_group_membership(
        XAmzTargetDescribeGroupMembership.AWS_IDENTITY_STORE_DESCRIBE_GROUP_MEMBERSHIP
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeGroupMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeGroupMembershipOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_group_membership.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeGroupMembershipErrorBody](amazon_iam_identity_center/errors/describe_group_membership_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_user(x_amz_target: XAmzTargetDescribeUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the user metadata and attributes from the UserId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.describe_user(XAmzTargetDescribeUser.AWS_IDENTITY_STORE_DESCRIBE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeUserErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.describe_user(XAmzTargetDescribeUser.AWS_IDENTITY_STORE_DESCRIBE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeUserOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeUserErrorBody](amazon_iam_identity_center/errors/describe_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_id(x_amz_target: XAmzTargetGetGroupIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves GroupId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.get_group_id(XAmzTargetGetGroupId.AWS_IDENTITY_STORE_GET_GROUP_ID)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupIdErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.get_group_id(XAmzTargetGetGroupId.AWS_IDENTITY_STORE_GET_GROUP_ID)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetGroupIdOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_group_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetGroupIdErrorBody](amazon_iam_identity_center/errors/get_group_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_membership_id(x_amz_target: XAmzTargetGetGroupMembershipIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the MembershipId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.get_group_membership_id(
        XAmzTargetGetGroupMembershipId.AWS_IDENTITY_STORE_GET_GROUP_MEMBERSHIP_ID
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupMembershipIdErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.get_group_membership_id(
        XAmzTargetGetGroupMembershipId.AWS_IDENTITY_STORE_GET_GROUP_MEMBERSHIP_ID
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetGroupMembershipIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetGroupMembershipIdOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_group_membership_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetGroupMembershipIdErrorBody](amazon_iam_identity_center/errors/get_group_membership_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_id(x_amz_target: XAmzTargetGetUserIdOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the UserId in an identity store. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.get_user_id(XAmzTargetGetUserId.AWS_IDENTITY_STORE_GET_USER_ID)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserIdErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.get_user_id(XAmzTargetGetUserId.AWS_IDENTITY_STORE_GET_USER_ID)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetUserIdErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetUserIdOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_user_id.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetUserIdErrorBody](amazon_iam_identity_center/errors/get_user_id_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def is_member_in_groups(x_amz_target: XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks the user's membership in all requested groups and returns if the member exists in all queried groups. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.is_member_in_groups(
        XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi.AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsMemberInGroupsErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.is_member_in_groups(
        XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApi.AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsMemberInGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnAwsSsoIdentityStoreApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_aws_sso_identity_store_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[IsMemberInGroupsErrorBody](amazon_iam_identity_center/errors/is_member_in_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_memberships(x_amz_target: XAmzTargetListGroupMembershipsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For the specified group in the specified identity store, returns the list of all GroupMembership objects and returns results in paginated form. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.list_group_memberships(
        XAmzTargetListGroupMemberships.AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupMembershipsErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.list_group_memberships(
        XAmzTargetListGroupMemberships.AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGroupMembershipsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_group_memberships.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListGroupMembershipsErrorBody](amazon_iam_identity_center/errors/list_group_memberships_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_group_memberships_for_member(x_amz_target: XAmzTargetListGroupMembershipsForMemberOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

For the specified member in the specified identity store, returns the list of all GroupMembership objects and returns results in paginated form. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.list_group_memberships_for_member(
        XAmzTargetListGroupMembershipsForMember.AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS_FOR_MEMBER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupMembershipsForMemberErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.list_group_memberships_for_member(
        XAmzTargetListGroupMembershipsForMember.AWS_IDENTITY_STORE_LIST_GROUP_MEMBERSHIPS_FOR_MEMBER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupMembershipsForMemberErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGroupMembershipsForMemberOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_group_memberships_for_member.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListGroupMembershipsForMemberErrorBody](amazon_iam_identity_center/errors/list_group_memberships_for_member_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_groups(x_amz_target: XAmzTargetListGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all groups in the identity store. Returns a paginated list of complete Group objects. Filtering for a Group by the DisplayName attribute is deprecated. Instead, use the GetGroupId API action. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.list_groups(XAmzTargetListGroups.AWS_IDENTITY_STORE_LIST_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupsErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.list_groups(XAmzTargetListGroups.AWS_IDENTITY_STORE_LIST_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListGroupsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListGroupsErrorBody](amazon_iam_identity_center/errors/list_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_users(x_amz_target: XAmzTargetListUsersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all users in the identity store. Returns a paginated list of complete User objects. Filtering for a User by the UserName attribute is deprecated. Instead, use the GetUserId API action. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.list_users(XAmzTargetListUsers.AWS_IDENTITY_STORE_LIST_USERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsersErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.list_users(XAmzTargetListUsers.AWS_IDENTITY_STORE_LIST_USERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListUsersOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_users.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListUsersErrorBody](amazon_iam_identity_center/errors/list_users_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group(x_amz_target: XAmzTargetUpdateGroupOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified group metadata and attributes in the specified identity store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.update_group(XAmzTargetUpdateGroup.AWS_IDENTITY_STORE_UPDATE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGroupErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.update_group(XAmzTargetUpdateGroup.AWS_IDENTITY_STORE_UPDATE_GROUP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateGroupErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateGroupOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_group.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateGroupErrorBody](amazon_iam_identity_center/errors/update_group_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user(x_amz_target: XAmzTargetUpdateUserOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified user metadata and attributes in the specified identity store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.aws_sso_identity_store.update_user(XAmzTargetUpdateUser.AWS_IDENTITY_STORE_UPDATE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUserErrorBody
```

**Async**

```python
try:
    await async_client.aws_sso_identity_store.update_user(XAmzTargetUpdateUser.AWS_IDENTITY_STORE_UPDATE_USER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateUserErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateUserOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_user.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateUserErrorBody](amazon_iam_identity_center/errors/update_user_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## IdentityStoreApi

> Source: [IdentityStoreApi](amazon_iam_identity_center/apis/identity_store_api.py)

<details>
<summary><code>def describe_identity_store(x_amz_target: XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about the specified identity store, including its Amazon Resource Name (ARN) and network configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.identity_store_api.describe_identity_store(
        XAmzTargetAwsSingleSignOnIdentityStoreApi.AWS_IDENTITY_STORE_DESCRIBE_IDENTITY_STORE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeIdentityStoreErrorBody
```

**Async**

```python
try:
    await async_client.identity_store_api.describe_identity_store(
        XAmzTargetAwsSingleSignOnIdentityStoreApi.AWS_IDENTITY_STORE_DESCRIBE_IDENTITY_STORE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeIdentityStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnIdentityStoreApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_identity_store_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeIdentityStoreErrorBody](amazon_iam_identity_center/errors/describe_identity_store_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_identity_stores(x_amz_target: XAmzTargetListIdentityStoresOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the identity stores that you have access to. This operation returns only the identity store ID and Amazon Resource Name (ARN) of each identity store. To obtain additional information about an identity store, call DescribeIdentityStore. This operation returns results in paginated form. Use the NextToken parameter to retrieve additional pages of results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.identity_store_api.list_identity_stores(XAmzTargetListIdentityStores.AWS_IDENTITY_STORE_LIST_IDENTITY_STORES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdentityStoresErrorBody
```

**Async**

```python
try:
    await async_client.identity_store_api.list_identity_stores(
        XAmzTargetListIdentityStores.AWS_IDENTITY_STORE_LIST_IDENTITY_STORES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListIdentityStoresErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListIdentityStoresOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_identity_stores.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListIdentityStoresErrorBody](amazon_iam_identity_center/errors/list_identity_stores_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_identity_store(x_amz_target: XAmzTargetUpdateIdentityStoreOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the configuration of the specified identity store, including its network configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.identity_store_api.update_identity_store(
        XAmzTargetUpdateIdentityStore.AWS_IDENTITY_STORE_UPDATE_IDENTITY_STORE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdentityStoreErrorBody
```

**Async**

```python
try:
    await async_client.identity_store_api.update_identity_store(
        XAmzTargetUpdateIdentityStore.AWS_IDENTITY_STORE_UPDATE_IDENTITY_STORE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateIdentityStoreErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateIdentityStoreOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_identity_store.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateIdentityStoreErrorBody](amazon_iam_identity_center/errors/update_identity_store_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Instance

> Source: [Instance](amazon_iam_identity_center/apis/instance.py)

<details>
<summary><code>def create_instance(x_amz_target: XAmzTargetAwsSingleSignOnInstanceApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an instance of IAM Identity Center for a standalone Amazon Web Services account that is not managed by Organizations or a member Amazon Web Services account in an organization. You can create only one instance per account and across all Amazon Web Services Regions. The CreateInstance request is rejected if the following apply: The instance is created within the organization management account. An instance already exists in the same account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance.create_instance(XAmzTargetAwsSingleSignOnInstanceApi.SWB_EXTERNAL_SERVICE_CREATE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instance.create_instance(
        XAmzTargetAwsSingleSignOnInstanceApi.SWB_EXTERNAL_SERVICE_CREATE_INSTANCE
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnInstanceApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_instance_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateInstanceErrorBody](amazon_iam_identity_center/errors/create_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_instance(x_amz_target: XAmzTargetDeleteInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the instance of IAM Identity Center. Only the account that owns the instance can call this API. Neither the delegated administrator nor member account can delete the organization instance, but those roles can delete their own instance.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance.delete_instance(XAmzTargetDeleteInstance.SWB_EXTERNAL_SERVICE_DELETE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instance.delete_instance(XAmzTargetDeleteInstance.SWB_EXTERNAL_SERVICE_DELETE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteInstanceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteInstanceErrorBody](amazon_iam_identity_center/errors/delete_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_instance(x_amz_target: XAmzTargetDescribeInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the details of an instance of IAM Identity Center. The status can be one of the following: CREATE_IN_PROGRESS - The instance is in the process of being created. When the instance is ready for use, DescribeInstance returns the status of ACTIVE. While the instance is in the CREATE_IN_PROGRESS state, you can call only DescribeInstance and DeleteInstance operations. DELETE_IN_PROGRESS - The instance is being deleted. Returns AccessDeniedException after the delete operation completes. ACTIVE - The instance is active.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance.describe_instance(XAmzTargetDescribeInstance.SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instance.describe_instance(XAmzTargetDescribeInstance.SWB_EXTERNAL_SERVICE_DESCRIBE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeInstanceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeInstanceErrorBody](amazon_iam_identity_center/errors/describe_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instances2(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the details of the organization and account instances of IAM Identity Center that were created in or visible to the account calling this API.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance.list_instances2(XAmzTargetListInstances.SWB_EXTERNAL_SERVICE_LIST_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstances2ErrorBody
```

**Async**

```python
try:
    await async_client.instance.list_instances2(XAmzTargetListInstances.SWB_EXTERNAL_SERVICE_LIST_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstances2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstancesOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListInstances2ErrorBody](amazon_iam_identity_center/errors/list_instances2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_instance(x_amz_target: XAmzTargetUpdateInstanceOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Update the details for the instance of IAM Identity Center that is owned by the Amazon Web Services account. In a single UpdateInstance request, you can perform only one of the following operations: Update the encryption configuration of the instance by specifying EncryptionConfiguration. Enable permission sets for the instance by specifying PermissionSetsEnabled. If you specify both EncryptionConfiguration and PermissionSetsEnabled in a request, the request returns a ValidationException. To perform both operations, call UpdateInstance separately for each. You can make the two calls in parallel.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance.update_instance(XAmzTargetUpdateInstance.SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceErrorBody
```

**Async**

```python
try:
    await async_client.instance.update_instance(XAmzTargetUpdateInstance.SWB_EXTERNAL_SERVICE_UPDATE_INSTANCE)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateInstanceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateInstanceOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_instance.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateInstanceErrorBody](amazon_iam_identity_center/errors/update_instance_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_iam_identity_center/apis/operations.py)

<details>
<summary><code>def create_token(*, body: TokenRequest | TokenRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTokenResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and returns access and refresh tokens for clients that are authenticated using client secrets. The access token can be used to fetch short-lived credentials for the assigned AWS accounts or to access application APIs using bearer authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_token(
        body=TokenRequest(
            client_id="_yzkThXVzLWVhc3QtMQEXAMPLECLIENTID",
            client_secret="VERYLONGSECRETeyJraWQiOiJrZXktMTU2NDAyODA5OSIsImFsZyI6IkhTMzg0In0",
            grant_type="urn:ietf:params:oauth:grant-type:device-code",
            device_code="yJraWQiOiJrZXktMTU2Njk2ODA4OCIsImFsZyI6IkhTMzIn0EXAMPLEDEVICECODE",
        ),
    )
    # TODO: Handle 'response' of type CreateTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_token(
        body=TokenRequest(
            client_id="_yzkThXVzLWVhc3QtMQEXAMPLECLIENTID",
            client_secret="VERYLONGSECRETeyJraWQiOiJrZXktMTU2NDAyODA5OSIsImFsZyI6IkhTMzg0In0",
            grant_type="urn:ietf:params:oauth:grant-type:device-code",
            device_code="yJraWQiOiJrZXktMTU2Njk2ODA4OCIsImFsZyI6IkhTMzIn0EXAMPLEDEVICECODE",
        ),
    )
    # TODO: Handle 'response' of type CreateTokenResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TokenRequest](amazon_iam_identity_center/models/token_request.py) \| [TokenRequestDict](amazon_iam_identity_center/models/token_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateTokenResponse](amazon_iam_identity_center/models/create_token_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateTokenErrorBody](amazon_iam_identity_center/errors/create_token_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OidcAccessDeniedException](amazon_iam_identity_center/models/oidc_access_denied_exception.py)</code> |
| 401 | <code>[InvalidClientException](amazon_iam_identity_center/models/invalid_client_exception.py)</code> |
| 500 | <code>[OidcInternalServerException](amazon_iam_identity_center/models/oidc_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_token_with_iam(*, body: TokenAwsIamTRequest | TokenAwsIamTRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateTokenWithIamResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and returns access and refresh tokens for authorized client applications that are authenticated using any IAM entity, such as a service role or user. These tokens might contain defined scopes that specify permissions such as read:profile or write:data. Through downscoping, you can use the scopes parameter to request tokens with reduced permissions compared to the original client application's permissions or, if applicable, the refresh token's scopes. The access token can be used to fetch short-lived credentials for the assigned Amazon Web Services accounts or to access application APIs using bearer authentication. This API is used with Signature Version 4. For more information, see Amazon Web Services Signature Version 4 for API Requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.create_token_with_iam(
        body=TokenAwsIamTRequest(
            client_id="arn:aws:sso::123456789012:application/ssoins-111111111111/apl-222222222222",
            grant_type="authorization_code",
            code="yJraWQiOiJrZXktMTU2Njk2ODA4OCIsImFsZyI6IkhTMzg0In0EXAMPLEAUTHCODE",
            scope=["openid", "aws", "sts:identity_context"],
            redirect_uri="https://mywebapp.example/redirect",
        ),
    )
    # TODO: Handle 'response' of type CreateTokenWithIamResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenWithIamErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.create_token_with_iam(
        body=TokenAwsIamTRequest(
            client_id="arn:aws:sso::123456789012:application/ssoins-111111111111/apl-222222222222",
            grant_type="authorization_code",
            code="yJraWQiOiJrZXktMTU2Njk2ODA4OCIsImFsZyI6IkhTMzg0In0EXAMPLEAUTHCODE",
            scope=["openid", "aws", "sts:identity_context"],
            redirect_uri="https://mywebapp.example/redirect",
        ),
    )
    # TODO: Handle 'response' of type CreateTokenWithIamResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTokenWithIamErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[TokenAwsIamTRequest](amazon_iam_identity_center/models/token_aws_iam_t_request.py) \| [TokenAwsIamTRequestDict](amazon_iam_identity_center/models/token_aws_iam_t_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateTokenWithIamResponse](amazon_iam_identity_center/models/create_token_with_iam_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateTokenWithIamErrorBody](amazon_iam_identity_center/errors/create_token_with_iam_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OidcAccessDeniedException](amazon_iam_identity_center/models/oidc_access_denied_exception.py)</code> |
| 401 | <code>[InvalidClientException](amazon_iam_identity_center/models/invalid_client_exception.py)</code> |
| 500 | <code>[OidcInternalServerException](amazon_iam_identity_center/models/oidc_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_application_provider(x_amz_target: XAmzTargetDescribeApplicationProviderOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a provider that can be used to connect an Amazon Web Services managed application or customer managed application to IAM Identity Center.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_application_provider(
        XAmzTargetDescribeApplicationProvider.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_PROVIDER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationProviderErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_application_provider(
        XAmzTargetDescribeApplicationProvider.SWB_EXTERNAL_SERVICE_DESCRIBE_APPLICATION_PROVIDER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeApplicationProviderErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeApplicationProviderOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_application_provider.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeApplicationProviderErrorBody](amazon_iam_identity_center/errors/describe_application_provider_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_assignment_configuration(x_amz_target: XAmzTargetGetApplicationAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the configuration of PutApplicationAssignmentConfiguration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_application_assignment_configuration(
        XAmzTargetGetApplicationAssignmentConfiguration.SWB_EXTERNAL_SERVICE_GET_APPLICATION_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAssignmentConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_application_assignment_configuration(
        XAmzTargetGetApplicationAssignmentConfiguration.SWB_EXTERNAL_SERVICE_GET_APPLICATION_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationAssignmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationAssignmentConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_application_assignment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetApplicationAssignmentConfigurationErrorBody](amazon_iam_identity_center/errors/get_application_assignment_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application_session_configuration(x_amz_target: XAmzTargetGetApplicationSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves the session configuration for an application in IAM Identity Center. The session configuration determines how users can access an application. This includes whether user background sessions are enabled. User background sessions allow users to start a job on a supported Amazon Web Services managed application without having to remain signed in to an active session while the job runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_application_session_configuration(
        XAmzTargetGetApplicationSessionConfiguration.SWB_EXTERNAL_SERVICE_GET_APPLICATION_SESSION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationSessionConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_application_session_configuration(
        XAmzTargetGetApplicationSessionConfiguration.SWB_EXTERNAL_SERVICE_GET_APPLICATION_SESSION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetApplicationSessionConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_get_application_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetApplicationSessionConfigurationErrorBody](amazon_iam_identity_center/errors/get_application_session_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_role_credentials(role_name: str, account_id: str, x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None) -> GetRoleCredentialsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the STS short-term credentials for a given role name that is assigned to the user.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_role_credentials(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetRoleCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoleCredentialsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_role_credentials(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetRoleCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetRoleCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>role_name</code> | <code>str</code> | The friendly name of the role that is assigned to the user. |
| <code>account_id</code> | <code>str</code> | The identifier for the AWS account that is assigned to the user. |
| <code>x_amz_sso_bearer_token</code> | <code>str</code> | The token issued by the CreateToken API call. For more information, see CreateToken in the IAM Identity Center OIDC API Reference Guide. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetRoleCredentialsResponse](amazon_iam_identity_center/models/get_role_credentials_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[GetRoleCredentialsErrorBody](amazon_iam_identity_center/errors/get_role_credentials_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_iam_identity_center/models/invalid_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_iam_identity_center/models/unauthorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_identity_center/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_iam_identity_center/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def is_member_in_groups2(x_amz_target: XAmzTargetIsMemberInGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Checks the user's membership in all requested groups and returns if the member exists in all queried groups. If you have access to a member account, you can use this API operation from the member account. For more information, see Limiting access to the identity store from member accounts in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.is_member_in_groups2(XAmzTargetIsMemberInGroups.AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsMemberInGroups2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.is_member_in_groups2(
        XAmzTargetIsMemberInGroups.AWS_IDENTITY_STORE_IS_MEMBER_IN_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type IsMemberInGroups2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetIsMemberInGroupsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_is_member_in_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[IsMemberInGroups2ErrorBody](amazon_iam_identity_center/errors/is_member_in_groups2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_assignments_for_principal(x_amz_target: XAmzTargetListAccountAssignmentsForPrincipalOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves a list of the IAM Identity Center associated Amazon Web Services accounts that the principal has access to. This action must be called from the management account containing your organization instance of IAM Identity Center. This action is not valid for account instances of IAM Identity Center.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_account_assignments_for_principal(
        XAmzTargetListAccountAssignmentsForPrincipal.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS_FOR_PRINCIPAL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentsForPrincipalErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_account_assignments_for_principal(
        XAmzTargetListAccountAssignmentsForPrincipal.SWB_EXTERNAL_SERVICE_LIST_ACCOUNT_ASSIGNMENTS_FOR_PRINCIPAL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountAssignmentsForPrincipalErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListAccountAssignmentsForPrincipalOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_account_assignments_for_principal.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountAssignmentsForPrincipalErrorBody](amazon_iam_identity_center/errors/list_account_assignments_for_principal_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_roles(account_id: str, x_amz_sso_bearer_token: str, *, next_token: str | None = None, max_result: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccountRolesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all roles that are assigned to the user for a given AWS account.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_account_roles("some example string", "some example string")
    # TODO: Handle 'response' of type ListAccountRolesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountRolesErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_account_roles("some example string", "some example string")
    # TODO: Handle 'response' of type ListAccountRolesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountRolesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>account_id</code> | <code>str</code> | The identifier for the AWS account that is assigned to the user. |
| <code>x_amz_sso_bearer_token</code> | <code>str</code> | The token issued by the CreateToken API call. For more information, see CreateToken in the IAM Identity Center OIDC API Reference Guide. |
| <code>next_token</code> | <code>str \| None</code> | The page token from the previous response output when you request subsequent pages.<br>**Default**: <code>None</code> |
| <code>max_result</code> | <code>int \| None</code> | The number of items that clients can request per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAccountRolesResponse](amazon_iam_identity_center/models/list_account_roles_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountRolesErrorBody](amazon_iam_identity_center/errors/list_account_roles_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_iam_identity_center/models/invalid_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_iam_identity_center/models/unauthorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_identity_center/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_iam_identity_center/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_accounts(x_amz_sso_bearer_token: str, *, next_token: str | None = None, max_result: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListAccountsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all AWS accounts assigned to the user. These AWS accounts are assigned by the administrator of the account. For more information, see Assign User Access in the IAM Identity Center User Guide. This operation returns a paginated response.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_accounts("some example string")
    # TODO: Handle 'response' of type ListAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_accounts("some example string")
    # TODO: Handle 'response' of type ListAccountsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListAccountsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_sso_bearer_token</code> | <code>str</code> | The token issued by the CreateToken API call. For more information, see CreateToken in the IAM Identity Center OIDC API Reference Guide. |
| <code>next_token</code> | <code>str \| None</code> | (Optional) When requesting subsequent pages, this is the page token from the previous response output.<br>**Default**: <code>None</code> |
| <code>max_result</code> | <code>int \| None</code> | This is the number of items clients can request per page.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListAccountsResponse](amazon_iam_identity_center/models/list_accounts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListAccountsErrorBody](amazon_iam_identity_center/errors/list_accounts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_iam_identity_center/models/invalid_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_iam_identity_center/models/unauthorized_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_iam_identity_center/models/resource_not_found_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_iam_identity_center/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_application_providers(x_amz_target: XAmzTargetListApplicationProvidersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the application providers configured in the IAM Identity Center identity store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_application_providers(
        XAmzTargetListApplicationProviders.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_PROVIDERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationProvidersErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_application_providers(
        XAmzTargetListApplicationProviders.SWB_EXTERNAL_SERVICE_LIST_APPLICATION_PROVIDERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationProvidersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListApplicationProvidersOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_application_providers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListApplicationProvidersErrorBody](amazon_iam_identity_center/errors/list_application_providers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def logout(x_amz_sso_bearer_token: str, *, request_options: RequestOptionsOrDict | None = None) -> str</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes the locally stored SSO tokens from the client-side cache and sends an API call to the IAM Identity Center service to invalidate the corresponding server-side IAM Identity Center sign in session. If a user uses IAM Identity Center to access the AWS CLI, the user’s IAM Identity Center sign in session is used to obtain an IAM session, as specified in the corresponding IAM Identity Center permission set. More specifically, IAM Identity Center assumes an IAM role in the target account on behalf of the user, and the corresponding temporary AWS credentials are returned to the client. After user logout, any existing IAM role sessions that were created by using IAM Identity Center permission sets continue based on the duration configured in the permission set. For more information, see User authentications in the IAM Identity Center User Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.logout("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LogoutErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.logout("some example string")
    # TODO: Handle 'response' of type str
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type LogoutErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_sso_bearer_token</code> | <code>str</code> | The token issued by the CreateToken API call. For more information, see CreateToken in the IAM Identity Center OIDC API Reference Guide. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>str</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[LogoutErrorBody](amazon_iam_identity_center/errors/logout_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidRequestException](amazon_iam_identity_center/models/invalid_request_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_iam_identity_center/models/unauthorized_exception.py)</code> |
| 429 | <code>[TooManyRequestsException](amazon_iam_identity_center/models/too_many_requests_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def provision_permission_set2(x_amz_target: XAmzTargetProvisionPermissionSetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The process by which a specified permission set is provisioned to the specified target.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.provision_permission_set2(
        XAmzTargetProvisionPermissionSet.SWB_EXTERNAL_SERVICE_PROVISION_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ProvisionPermissionSet2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.provision_permission_set2(
        XAmzTargetProvisionPermissionSet.SWB_EXTERNAL_SERVICE_PROVISION_PERMISSION_SET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ProvisionPermissionSet2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetProvisionPermissionSetOrStr](amazon_iam_identity_center/models/enums/x_amz_target_provision_permission_set.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ProvisionPermissionSet2ErrorBody](amazon_iam_identity_center/errors/provision_permission_set2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_application_assignment_configuration(x_amz_target: XAmzTargetPutApplicationAssignmentConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Configure how users gain access to an application. If AssignmentsRequired is true (default value), users don’t have access to the application unless an assignment is created using the CreateApplicationAssignment API. If false, all users have access to the application. If an assignment is created using CreateApplicationAssignment., the user retains access if AssignmentsRequired is set to true.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_application_assignment_configuration(
        XAmzTargetPutApplicationAssignmentConfiguration.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAssignmentConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_application_assignment_configuration(
        XAmzTargetPutApplicationAssignmentConfiguration.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_ASSIGNMENT_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationAssignmentConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutApplicationAssignmentConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_put_application_assignment_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutApplicationAssignmentConfigurationErrorBody](amazon_iam_identity_center/errors/put_application_assignment_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_application_session_configuration(x_amz_target: XAmzTargetPutApplicationSessionConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the session configuration for an application in IAM Identity Center. The session configuration determines how users can access an application. This includes whether user background sessions are enabled. User background sessions allow users to start a job on a supported Amazon Web Services managed application without having to remain signed in to an active session while the job runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_application_session_configuration(
        XAmzTargetPutApplicationSessionConfiguration.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_SESSION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationSessionConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_application_session_configuration(
        XAmzTargetPutApplicationSessionConfiguration.SWB_EXTERNAL_SERVICE_PUT_APPLICATION_SESSION_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutApplicationSessionConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutApplicationSessionConfigurationOrStr](amazon_iam_identity_center/models/enums/x_amz_target_put_application_session_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[PutApplicationSessionConfigurationErrorBody](amazon_iam_identity_center/errors/put_application_session_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def register_client(*, body: ClientRegisterRequest | ClientRegisterRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> RegisterClientResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Registers a public client with IAM Identity Center. This allows clients to perform authorization using the authorization code grant with Proof Key for Code Exchange (PKCE) or the device code grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.register_client(
        body=ClientRegisterRequest(
            client_name="My IDE Plugin",
            client_type="public",
            scopes=["sso:account:access", "codewhisperer:completions"],
            redirect_uris=["127.0.0.1:PORT/oauth/callback"],
            grant_types=["authorization_code", "refresh_token"],
            issuer_url="https://identitycenter.amazonaws.com/ssoins-1111111111111111",
            entitled_application_arn="arn:aws:sso::ACCOUNTID:application/ssoins-1111111111111111/apl-1111111111111111",
        ),
    )
    # TODO: Handle 'response' of type RegisterClientResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterClientErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.register_client(
        body=ClientRegisterRequest(
            client_name="My IDE Plugin",
            client_type="public",
            scopes=["sso:account:access", "codewhisperer:completions"],
            redirect_uris=["127.0.0.1:PORT/oauth/callback"],
            grant_types=["authorization_code", "refresh_token"],
            issuer_url="https://identitycenter.amazonaws.com/ssoins-1111111111111111",
            entitled_application_arn="arn:aws:sso::ACCOUNTID:application/ssoins-1111111111111111/apl-1111111111111111",
        ),
    )
    # TODO: Handle 'response' of type RegisterClientResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RegisterClientErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ClientRegisterRequest](amazon_iam_identity_center/models/client_register_request.py) \| [ClientRegisterRequestDict](amazon_iam_identity_center/models/client_register_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[RegisterClientResponse](amazon_iam_identity_center/models/register_client_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[RegisterClientErrorBody](amazon_iam_identity_center/errors/register_client_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[InvalidClientMetadataException](amazon_iam_identity_center/models/invalid_client_metadata_exception.py)</code> |
| 500 | <code>[OidcInternalServerException](amazon_iam_identity_center/models/oidc_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_device_authorization(*, body: DeviceAuthorizationRequest | DeviceAuthorizationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartDeviceAuthorizationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Initiates device authorization by requesting a pair of verification codes from the authorization service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_device_authorization(
        body=DeviceAuthorizationRequest(
            client_id="_yzkThXVzLWVhc3QtMQEXAMPLECLIENTID",
            client_secret="VERYLONGSECRETeyJraWQiOiJrZXktMTU2NDAyODA5OSIsImFsZyI6IkhTMzg0In0",
            start_url="https://identitycenter.amazonaws.com/ssoins-111111111111",
        ),
    )
    # TODO: Handle 'response' of type StartDeviceAuthorizationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDeviceAuthorizationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_device_authorization(
        body=DeviceAuthorizationRequest(
            client_id="_yzkThXVzLWVhc3QtMQEXAMPLECLIENTID",
            client_secret="VERYLONGSECRETeyJraWQiOiJrZXktMTU2NDAyODA5OSIsImFsZyI6IkhTMzg0In0",
            start_url="https://identitycenter.amazonaws.com/ssoins-111111111111",
        ),
    )
    # TODO: Handle 'response' of type StartDeviceAuthorizationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartDeviceAuthorizationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[DeviceAuthorizationRequest](amazon_iam_identity_center/models/device_authorization_request.py) \| [DeviceAuthorizationRequestDict](amazon_iam_identity_center/models/device_authorization_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartDeviceAuthorizationResponse](amazon_iam_identity_center/models/start_device_authorization_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[StartDeviceAuthorizationErrorBody](amazon_iam_identity_center/errors/start_device_authorization_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[OidcInvalidRequestException](amazon_iam_identity_center/models/oidc_invalid_request_exception.py)</code> |
| 401 | <code>[InvalidClientException](amazon_iam_identity_center/models/invalid_client_exception.py)</code> |
| 500 | <code>[OidcInternalServerException](amazon_iam_identity_center/models/oidc_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Region

> Source: [Region](amazon_iam_identity_center/apis/region.py)

<details>
<summary><code>def add_region(x_amz_target: XAmzTargetAwsSingleSignOnRegionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a Region to an IAM Identity Center instance. This operation initiates an asynchronous workflow to replicate the IAM Identity Center instance to the target Region. The Region status is set to ADDING at first and changes to ACTIVE when the workflow completes. To use this operation, your IAM Identity Center instance and the target Region must meet the requirements described in the IAM Identity Center User Guide. The following actions are related to AddRegion: RemoveRegion DescribeRegion ListRegions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.region.add_region(XAmzTargetAwsSingleSignOnRegionApi.SWB_EXTERNAL_SERVICE_ADD_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddRegionErrorBody
```

**Async**

```python
try:
    await async_client.region.add_region(XAmzTargetAwsSingleSignOnRegionApi.SWB_EXTERNAL_SERVICE_ADD_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnRegionApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_region_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[AddRegionErrorBody](amazon_iam_identity_center/errors/add_region_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_region(x_amz_target: XAmzTargetDescribeRegionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a specific Region enabled in an IAM Identity Center instance. Details include the Region name, current status (ACTIVE, ADDING, or REMOVING), the date when the Region was added, and whether it is the primary Region. The request must be made from one of the enabled Regions of the IAM Identity Center instance. The following actions are related to DescribeRegion: AddRegion RemoveRegion ListRegions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.region.describe_region(XAmzTargetDescribeRegion.SWB_EXTERNAL_SERVICE_DESCRIBE_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRegionErrorBody
```

**Async**

```python
try:
    await async_client.region.describe_region(XAmzTargetDescribeRegion.SWB_EXTERNAL_SERVICE_DESCRIBE_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeRegionOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_region.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeRegionErrorBody](amazon_iam_identity_center/errors/describe_region_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_regions(x_amz_target: XAmzTargetListRegionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all enabled Regions of an IAM Identity Center instance, including those that are being added or removed. This operation returns Regions with ACTIVE, ADDING, or REMOVING status. The following actions are related to ListRegions: AddRegion RemoveRegion DescribeRegion

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.region.list_regions(XAmzTargetListRegions.SWB_EXTERNAL_SERVICE_LIST_REGIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRegionsErrorBody
```

**Async**

```python
try:
    await async_client.region.list_regions(XAmzTargetListRegions.SWB_EXTERNAL_SERVICE_LIST_REGIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListRegionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListRegionsOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_regions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListRegionsErrorBody](amazon_iam_identity_center/errors/list_regions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_region(x_amz_target: XAmzTargetRemoveRegionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an additional Region from an IAM Identity Center instance. This operation initiates an asynchronous workflow to clean up IAM Identity Center resources in the specified additional Region. The Region status is set to REMOVING and the Region record is deleted when the workflow completes. The request must be made from the primary Region. The target Region cannot be the primary Region, and no other add or remove Region workflows can be in progress. The following actions are related to RemoveRegion: AddRegion DescribeRegion ListRegions

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.region.remove_region(XAmzTargetRemoveRegion.SWB_EXTERNAL_SERVICE_REMOVE_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveRegionErrorBody
```

**Async**

```python
try:
    await async_client.region.remove_region(XAmzTargetRemoveRegion.SWB_EXTERNAL_SERVICE_REMOVE_REGION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveRegionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveRegionOrStr](amazon_iam_identity_center/models/enums/x_amz_target_remove_region.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[RemoveRegionErrorBody](amazon_iam_identity_center/errors/remove_region_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TrustedTokenIssuer

> Source: [TrustedTokenIssuer](amazon_iam_identity_center/apis/trusted_token_issuer.py)

<details>
<summary><code>def create_trusted_token_issuer(x_amz_target: XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a connection to a trusted token issuer in an instance of IAM Identity Center. A trusted token issuer enables trusted identity propagation to be used with applications that authenticate outside of Amazon Web Services. This trusted token issuer describes an external identity provider (IdP) that can generate claims or assertions in the form of access tokens for a user. Applications enabled for IAM Identity Center can use these tokens for authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.trusted_token_issuer.create_trusted_token_issuer(
        XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi.SWB_EXTERNAL_SERVICE_CREATE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTrustedTokenIssuerErrorBody
```

**Async**

```python
try:
    await async_client.trusted_token_issuer.create_trusted_token_issuer(
        XAmzTargetAwsSingleSignOnTrustedTokenIssuerApi.SWB_EXTERNAL_SERVICE_CREATE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateTrustedTokenIssuerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAwsSingleSignOnTrustedTokenIssuerApiOrStr](amazon_iam_identity_center/models/enums/x_amz_target_aws_single_sign_on_trusted_token_issuer_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[CreateTrustedTokenIssuerErrorBody](amazon_iam_identity_center/errors/create_trusted_token_issuer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 402, 403, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_trusted_token_issuer(x_amz_target: XAmzTargetDeleteTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a trusted token issuer configuration from an instance of IAM Identity Center. Deleting this trusted token issuer configuration will cause users to lose access to any applications that are configured to use the trusted token issuer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.trusted_token_issuer.delete_trusted_token_issuer(
        XAmzTargetDeleteTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_DELETE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustedTokenIssuerErrorBody
```

**Async**

```python
try:
    await async_client.trusted_token_issuer.delete_trusted_token_issuer(
        XAmzTargetDeleteTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_DELETE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteTrustedTokenIssuerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteTrustedTokenIssuerOrStr](amazon_iam_identity_center/models/enums/x_amz_target_delete_trusted_token_issuer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DeleteTrustedTokenIssuerErrorBody](amazon_iam_identity_center/errors/delete_trusted_token_issuer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_trusted_token_issuer(x_amz_target: XAmzTargetDescribeTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves details about a trusted token issuer configuration stored in an instance of IAM Identity Center. Details include the name of the trusted token issuer, the issuer URL, and the path of the source attribute and the destination attribute for a trusted token issuer configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.trusted_token_issuer.describe_trusted_token_issuer(
        XAmzTargetDescribeTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_DESCRIBE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTrustedTokenIssuerErrorBody
```

**Async**

```python
try:
    await async_client.trusted_token_issuer.describe_trusted_token_issuer(
        XAmzTargetDescribeTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_DESCRIBE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeTrustedTokenIssuerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeTrustedTokenIssuerOrStr](amazon_iam_identity_center/models/enums/x_amz_target_describe_trusted_token_issuer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[DescribeTrustedTokenIssuerErrorBody](amazon_iam_identity_center/errors/describe_trusted_token_issuer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_trusted_token_issuers(x_amz_target: XAmzTargetListTrustedTokenIssuersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the trusted token issuers configured in an instance of IAM Identity Center.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.trusted_token_issuer.list_trusted_token_issuers(
        XAmzTargetListTrustedTokenIssuers.SWB_EXTERNAL_SERVICE_LIST_TRUSTED_TOKEN_ISSUERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTrustedTokenIssuersErrorBody
```

**Async**

```python
try:
    await async_client.trusted_token_issuer.list_trusted_token_issuers(
        XAmzTargetListTrustedTokenIssuers.SWB_EXTERNAL_SERVICE_LIST_TRUSTED_TOKEN_ISSUERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTrustedTokenIssuersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListTrustedTokenIssuersOrStr](amazon_iam_identity_center/models/enums/x_amz_target_list_trusted_token_issuers.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[ListTrustedTokenIssuersErrorBody](amazon_iam_identity_center/errors/list_trusted_token_issuers_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_trusted_token_issuer(x_amz_target: XAmzTargetUpdateTrustedTokenIssuerOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the name of the trusted token issuer, or the path of a source attribute or destination attribute for a trusted token issuer configuration. Updating this trusted token issuer configuration might cause users to lose access to any applications that are configured to use the trusted token issuer.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.trusted_token_issuer.update_trusted_token_issuer(
        XAmzTargetUpdateTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_UPDATE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTrustedTokenIssuerErrorBody
```

**Async**

```python
try:
    await async_client.trusted_token_issuer.update_trusted_token_issuer(
        XAmzTargetUpdateTrustedTokenIssuer.SWB_EXTERNAL_SERVICE_UPDATE_TRUSTED_TOKEN_ISSUER
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateTrustedTokenIssuerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateTrustedTokenIssuerOrStr](amazon_iam_identity_center/models/enums/x_amz_target_update_trusted_token_issuer.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_iam_identity_center/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_iam_identity_center/core/exceptions.py)&#91;[UpdateTrustedTokenIssuerErrorBody](amazon_iam_identity_center/errors/update_trusted_token_issuer_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 403, 404, 409, 429, 500 | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_iam_identity_center/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

