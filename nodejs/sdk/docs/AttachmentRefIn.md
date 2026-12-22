# AttachmentRefIn

A file staged in the chat\'s workspace, as nnext\'s upload returned it.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  | [default to undefined]
**filename** | **string** |  | [default to undefined]
**content_type** | **string** |  | [default to undefined]
**size_bytes** | **number** |  | [default to undefined]
**workspace_path** | **string** |  | [default to undefined]
**audience** | **string** |  | [optional] [default to AudienceEnum_user]

## Example

```typescript
import { AttachmentRefIn } from '@neulandai/neuland-hub-sdk';

const instance: AttachmentRefIn = {
    id,
    filename,
    content_type,
    size_bytes,
    workspace_path,
    audience,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
