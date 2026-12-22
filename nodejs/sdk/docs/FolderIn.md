# FolderIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** | Name of the folder, 1 to 64 characters after trimming. | [default to undefined]
**is_public** | **boolean** | Whether everyone in the tenant sees the folder; needs the permission that public items of this kind need. | [optional] [default to false]

## Example

```typescript
import { FolderIn } from '@neulandai/neuland-hub-sdk';

const instance: FolderIn = {
    name,
    is_public,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
