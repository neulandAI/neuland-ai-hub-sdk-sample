# CustomModelTestIn

A (possibly unsaved) configuration to probe. With `model_id`, the stored model fills in whatever is omitted, so a saved key need not be re-entered.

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
**model_id** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { CustomModelTestIn } from '@neulandai/neuland-hub-sdk';

const instance: CustomModelTestIn = {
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
    model_id,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
