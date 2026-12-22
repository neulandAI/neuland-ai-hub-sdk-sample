# ActivateBody

`space_id` is the chat\'s space the file was activated from; `legacy_workflow_id` is the public id of the legacy workflow the Routine replaces; `agent_id` the named agent a playbook is activated onto, which nnext requires of one; `settings` the values its `settings.<key>` names, which nnext reads at activation.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document** | **string** |  | [default to undefined]
**format** | **string** |  | [optional] [default to undefined]
**space_id** | **string** |  | [optional] [default to undefined]
**legacy_workflow_id** | **string** |  | [optional] [default to undefined]
**agent_id** | **string** |  | [optional] [default to undefined]
**settings** | **{ [key: string]: any; }** |  | [optional] [default to undefined]

## Example

```typescript
import { ActivateBody } from '@neulandai/neuland-hub-sdk';

const instance: ActivateBody = {
    document,
    format,
    space_id,
    legacy_workflow_id,
    agent_id,
    settings,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
