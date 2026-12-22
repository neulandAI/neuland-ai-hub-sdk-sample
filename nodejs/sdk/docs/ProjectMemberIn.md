# ProjectMemberIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**user_id** | **string** | Public id of the user to add to the project. | [default to undefined]
**tier** | [**Tier**](Tier.md) | Tier to grant: one of &#x60;viewer&#x60;, &#x60;editor&#x60;. | [default to undefined]
**role** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { ProjectMemberIn } from '@neulandai/neuland-hub-sdk';

const instance: ProjectMemberIn = {
    user_id,
    tier,
    role,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
