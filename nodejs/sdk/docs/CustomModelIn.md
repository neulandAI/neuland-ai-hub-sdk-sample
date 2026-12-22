# CustomModelIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**hosting** | [**Hosting**](Hosting.md) |  | [optional] [default to undefined]
**provider** | **string** |  | [optional] [default to undefined]
**deployment_name** | **string** |  | [optional] [default to undefined]
**endpoint** | **string** |  | [optional] [default to undefined]
**api_version** | **string** |  | [optional] [default to undefined]
**api_key** | **string** |  | [optional] [default to undefined]
**service_account_info** | **{ [key: string]: any; }** |  | [optional] [default to undefined]
**project_id** | **string** |  | [optional] [default to undefined]
**region** | **string** |  | [optional] [default to undefined]
**type** | **string** |  | [optional] [default to undefined]
**max_tokens** | **number** |  | [optional] [default to undefined]
**timeout** | **number** |  | [optional] [default to undefined]
**temperature** | **number** |  | [optional] [default to undefined]
**name** | **string** |  | [optional] [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] [default to undefined]
**multi_modal** | **boolean** |  | [optional] [default to undefined]
**gdpr_compliant** | **boolean** |  | [optional] [default to undefined]
**supports_reasoning_effort** | **boolean** |  | [optional] [default to undefined]
**reasoning_efforts** | **Array&lt;string&gt;** |  | [optional] [default to undefined]
**cost_prompt_tokens** | [**CostPromptTokens**](CostPromptTokens.md) |  | [optional] [default to undefined]
**cost_completion_tokens** | [**CostCompletionTokens**](CostCompletionTokens.md) |  | [optional] [default to undefined]
**cost_cached_tokens** | [**CostCachedTokens**](CostCachedTokens.md) |  | [optional] [default to undefined]
**enabled** | **boolean** | Turn the model on for the tenant right away. | [optional] [default to true]

## Example

```typescript
import { CustomModelIn } from '@neulandai/neuland-hub-sdk';

const instance: CustomModelIn = {
    hosting,
    provider,
    deployment_name,
    endpoint,
    api_version,
    api_key,
    service_account_info,
    project_id,
    region,
    type,
    max_tokens,
    timeout,
    temperature,
    name,
    description,
    tier,
    multi_modal,
    gdpr_compliant,
    supports_reasoning_effort,
    reasoning_efforts,
    cost_prompt_tokens,
    cost_completion_tokens,
    cost_cached_tokens,
    enabled,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
