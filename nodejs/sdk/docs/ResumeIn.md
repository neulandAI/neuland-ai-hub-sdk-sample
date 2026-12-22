# ResumeIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**decision** | **string** | How to resolve the pause: approve/reject/edit a gated tool call, respond to answer a clarification question, or once/always where a spaces approval offers them. Always also keeps the hosts a command asked for allowed in the chat\&#39;s space. | [default to undefined]
**edited_args** | **{ [key: string]: any; }** |  | [optional] [default to undefined]
**answers** | [**Array&lt;ClarificationAnswer&gt;**](ClarificationAnswer.md) |  | [optional] [default to undefined]
**gate_id** | **string** |  | [optional] [default to undefined]
**attachments** | [**Array&lt;AttachmentRefIn&gt;**](AttachmentRefIn.md) |  | [optional] [default to undefined]
**model** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { ResumeIn } from '@neulandai/neuland-hub-sdk';

const instance: ResumeIn = {
    decision,
    edited_args,
    answers,
    gate_id,
    attachments,
    model,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
