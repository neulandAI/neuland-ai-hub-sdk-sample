# CustomConnectorUpdate


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **string** |  | [optional] [default to undefined]
**description** | **string** |  | [optional] [default to undefined]
**enabled** | **boolean** |  | [optional] [default to undefined]
**send_identity** | **boolean** |  | [optional] [default to undefined]
**trusted** | **boolean** |  | [optional] [default to undefined]
**approval** | **string** |  | [optional] [default to undefined]
**url** | **string** |  | [optional] [default to undefined]
**headers** | **{ [key: string]: string; }** |  | [optional] [default to undefined]
**auth_mode** | **string** |  | [optional] [default to undefined]
**oauth_client_mode** | **string** |  | [optional] [default to undefined]
**oauth_client_id** | **string** |  | [optional] [default to undefined]
**oauth_client_secret** | **string** |  | [optional] [default to undefined]
**expected_url** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { CustomConnectorUpdate } from '@neulandai/neuland-hub-sdk';

const instance: CustomConnectorUpdate = {
    name,
    description,
    enabled,
    send_identity,
    trusted,
    approval,
    url,
    headers,
    auth_mode,
    oauth_client_mode,
    oauth_client_id,
    oauth_client_secret,
    expected_url,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
