# AgentUsage


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**public_id** | **string** | Public id of the agent. | [default to undefined]
**name** | **string** |  | [default to undefined]
**source** | **string** | marketplace: installed from the catalog. tenant: shared with the whole tenant. personal: your own. shared: shared with you. | [default to undefined]
**tags** | **Array&lt;string&gt;** | Tenant tags on the agent. | [default to undefined]
**runs** | **number** | Conversations with the agent that had usage in the month. | [default to undefined]
**messages** | **number** | Messages you sent to the agent. | [default to undefined]
**cost** | **number** |  | [default to undefined]

## Example

```typescript
import { AgentUsage } from '@neulandai/neuland-hub-sdk';

const instance: AgentUsage = {
    public_id,
    name,
    source,
    tags,
    runs,
    messages,
    cost,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
