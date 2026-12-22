# CustomModelConfigOut

What the edit form needs to prefill a tenant\'s model; secrets are never sent.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **string** |  | [default to undefined]
**hosting** | [**Hosting**](Hosting.md) |  | [default to undefined]
**name** | **string** |  | [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**provider** | **string** |  | [default to undefined]
**deployment_name** | **string** |  | [default to undefined]
**endpoint** | **string** |  | [optional] [default to undefined]
**api_version** | **string** |  | [optional] [default to undefined]
**project_id** | **string** |  | [optional] [default to undefined]
**region** | **string** |  | [optional] [default to undefined]
**has_api_key** | **boolean** |  | [default to undefined]
**has_service_account** | **boolean** |  | [default to undefined]
**type** | **string** |  | [default to undefined]
**tier** | [**ModelTierEnum**](ModelTierEnum.md) |  | [optional] [default to undefined]
**multi_modal** | **boolean** |  | [default to undefined]
**gdpr_compliant** | **boolean** |  | [default to undefined]
**supports_reasoning_effort** | **boolean** |  | [default to undefined]
**reasoning_efforts** | **Array&lt;string&gt;** |  | [optional] [default to undefined]
**max_tokens** | **number** |  | [default to undefined]
**timeout** | **number** |  | [default to undefined]
**temperature** | **number** |  | [optional] [default to undefined]
**cost_prompt_tokens** | **string** |  | [default to undefined]
**cost_completion_tokens** | **string** |  | [default to undefined]
**cost_cached_tokens** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { CustomModelConfigOut } from '@neulandai/neuland-hub-sdk';

const instance: CustomModelConfigOut = {
    id,
    hosting,
    name,
    description,
    provider,
    deployment_name,
    endpoint,
    api_version,
    project_id,
    region,
    has_api_key,
    has_service_account,
    type,
    tier,
    multi_modal,
    gdpr_compliant,
    supports_reasoning_effort,
    reasoning_efforts,
    max_tokens,
    timeout,
    temperature,
    cost_prompt_tokens,
    cost_completion_tokens,
    cost_cached_tokens,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
