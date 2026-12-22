# SsoConnectionDeletedOut


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**sessions_ended** | **number** | Sessions signed in through it, ended. | [default to undefined]
**users_deactivated** | **number** | Users who could sign in only through it, deactivated; their data is kept. | [default to undefined]

## Example

```typescript
import { SsoConnectionDeletedOut } from '@neulandai/neuland-hub-sdk';

const instance: SsoConnectionDeletedOut = {
    sessions_ended,
    users_deactivated,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
