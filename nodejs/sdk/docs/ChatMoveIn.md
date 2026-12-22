# ChatMoveIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**project_id** | **string** | Public id of the project to move it into. | [default to undefined]
**_private** | **boolean** | True (the default): the chat stays its owner\&#39;s own, and only they see it in the project, whatever it was before; a shared chat moved without false turns private and takes its files along. False: every member of the project can read all of it, its files included, and files sent while it was shared in another project become this project\&#39;s files. On the Spaces runtime a shared chat is a team chat, where the agent answers only when mentioned. A chat with messages, files or libraries from other people cannot move in shared, nor leave the shared project chat they wrote in. | [optional] [default to true]

## Example

```typescript
import { ChatMoveIn } from '@neulandai/neuland-hub-sdk';

const instance: ChatMoveIn = {
    project_id,
    _private,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
