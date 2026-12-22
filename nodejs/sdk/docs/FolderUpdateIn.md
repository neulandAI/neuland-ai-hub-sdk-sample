# FolderUpdateIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** | New name, 1 to 64 characters after trimming. | [optional] [default to undefined]
**is_public** | **boolean** | True shares the folder with the tenant (needs the permission public items of this kind need); false makes it private again. | [optional] [default to undefined]

## Example

```typescript
import { FolderUpdateIn } from '@neulandai/neuland-hub-sdk';

const instance: FolderUpdateIn = {
    name,
    is_public,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
