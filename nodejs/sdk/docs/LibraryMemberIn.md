# LibraryMemberIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **string** | Public id of the user to add as a member. | [default to undefined]
**tier** | [**Tier**](Tier.md) | Tier to grant: one of viewer, editor. | [default to undefined]
**role** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { LibraryMemberIn } from '@neulandai/neuland-hub-sdk';

const instance: LibraryMemberIn = {
    user_id,
    tier,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
