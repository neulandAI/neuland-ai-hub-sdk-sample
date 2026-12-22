# ProjectMemberOut

A membership as written: the member and the tier they now hold.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**tenant_id** | **number** | Internal id of the project\&#39;s tenant. | [default to undefined]
**project_id** | **number** | Internal id of the project. | [default to undefined]
**user_id** | **number** | Internal id of the member user. | [default to undefined]
**tier** | [**Tier**](Tier.md) | Tier the member now holds. | [default to undefined]
**role** | **string** | Deprecated: &#x60;OWNER&#x60; or &#x60;MEMBER&#x60; (&#x60;MEMBER&#x60; covers viewer and editor, so don\&#39;t send it back). Use &#x60;tier&#x60;. | [default to undefined]

## Example

```typescript
import { ProjectMemberOut } from '@neulandai/neuland-hub-sdk';

const instance: ProjectMemberOut = {
    tenant_id,
    project_id,
    user_id,
    tier,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
