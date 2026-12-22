# ProjectUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** | Display name of the project. Omit to keep the current name. | [optional] [default to undefined]
**description_show_in_chat** | **boolean** | Whether the project description is shown to users in chat. | [optional] [default to false]
**description** | **string** |  | [optional] [default to undefined]
**briefing** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { ProjectUpdate } from '@neulandai/neuland-hub-sdk';

const instance: ProjectUpdate = {
    name,
    description_show_in_chat,
    description,
    briefing,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
