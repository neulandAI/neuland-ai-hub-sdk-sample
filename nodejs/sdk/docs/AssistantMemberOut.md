# AssistantMemberOut

An assistant membership, identifying the assistant and member by public id.  `assistant_id`/`user_id` (int) are kept alongside the public ids (dual-key — both are returned permanently); external clients should reference `assistant_public_id`/`user_public_id`.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**assistant_id** | **number** | Internal id of the assistant (deprecated; use assistant_public_id). | [default to undefined]
**assistant_public_id** | **string** | Public id of the assistant. | [default to undefined]
**user_id** | **number** | Internal id of the member user (deprecated; use user_public_id). | [default to undefined]
**user_public_id** | **string** | Public id of the member user. | [default to undefined]
**granted_via** | [**AssistantMemberGrantedViaEnum**](AssistantMemberGrantedViaEnum.md) | How the membership was granted. | [default to undefined]
**tier** | [**AssistantTierEnum**](AssistantTierEnum.md) | The member\&#39;s tier: &#x60;viewer&#x60; or &#x60;editor&#x60;. | [default to undefined]

## Example

```typescript
import { AssistantMemberOut } from '@neulandai/neuland-hub-sdk';

const instance: AssistantMemberOut = {
    assistant_id,
    assistant_public_id,
    user_id,
    user_public_id,
    granted_via,
    tier,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
