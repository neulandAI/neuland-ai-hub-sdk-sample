# neuland_hub_sdk.Usage

All URIs are relative to */api/hub*

Method | HTTP request | Description
------------- | ------------- | -------------
[**llm_my_agents_usage**](Usage.md#llm_my_agents_usage) | **GET** /llm/usage/me/agents | Get the agents I used
[**llm_my_daily_usage**](Usage.md#llm_my_daily_usage) | **GET** /llm/usage/me/daily | Get my tokens per day
[**llm_my_data**](Usage.md#llm_my_data) | **GET** /llm/usage/me/data | Count the chats and files the HUB stores for me
[**llm_my_usage_breakdown**](Usage.md#llm_my_usage_breakdown) | **GET** /llm/usage/me/breakdown | Get my usage by model and by HUB app
[**llm_my_usage_months**](Usage.md#llm_my_usage_months) | **GET** /llm/usage/me/months | List the months I have usage in
[**llm_my_usage_summary**](Usage.md#llm_my_usage_summary) | **GET** /llm/usage/me/summary | Get my monthly cost, budget and activity


# **llm_my_agents_usage**
> AgentsUsageResponse llm_my_agents_usage(month=month, cookie_name=cookie_name)

Get the agents I used

Agents you worked with in the month, with runs, messages and cost.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.agents_usage_response import AgentsUsageResponse
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    month = 'month_example' # str | Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get the agents I used
        api_response = api_instance.llm_my_agents_usage(month=month, cookie_name=cookie_name)
        print("The response of Usage->llm_my_agents_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_agents_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**| Month to report on (YYYY-MM, UTC). Defaults to the current month. | [optional] 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**AgentsUsageResponse**](AgentsUsageResponse.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llm_my_daily_usage**
> DailyUsageResponse llm_my_daily_usage(month=month, cookie_name=cookie_name)

Get my tokens per day

Tokens and cost for every day of the month, with the daily budget line and
the days well above it flagged.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.daily_usage_response import DailyUsageResponse
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    month = 'month_example' # str | Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get my tokens per day
        api_response = api_instance.llm_my_daily_usage(month=month, cookie_name=cookie_name)
        print("The response of Usage->llm_my_daily_usage:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_daily_usage: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**| Month to report on (YYYY-MM, UTC). Defaults to the current month. | [optional] 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**DailyUsageResponse**](DailyUsageResponse.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llm_my_data**
> MyDataOut llm_my_data(cookie_name=cookie_name)

Count the chats and files the HUB stores for me

Your chats and uploaded files, as of now.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.my_data_out import MyDataOut
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Count the chats and files the HUB stores for me
        api_response = api_instance.llm_my_data(cookie_name=cookie_name)
        print("The response of Usage->llm_my_data:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_data: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**MyDataOut**](MyDataOut.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llm_my_usage_breakdown**
> UsageBreakdown llm_my_usage_breakdown(month=month, cookie_name=cookie_name)

Get my usage by model and by HUB app

Your messages per model and your cost per HUB app (chat, agents, workflows,
API).

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.usage_breakdown import UsageBreakdown
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    month = 'month_example' # str | Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get my usage by model and by HUB app
        api_response = api_instance.llm_my_usage_breakdown(month=month, cookie_name=cookie_name)
        print("The response of Usage->llm_my_usage_breakdown:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_usage_breakdown: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**| Month to report on (YYYY-MM, UTC). Defaults to the current month. | [optional] 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**UsageBreakdown**](UsageBreakdown.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llm_my_usage_months**
> UsageMonths llm_my_usage_months(cookie_name=cookie_name)

List the months I have usage in

Months to offer in the month picker, newest first.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.usage_months import UsageMonths
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # List the months I have usage in
        api_response = api_instance.llm_my_usage_months(cookie_name=cookie_name)
        print("The response of Usage->llm_my_usage_months:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_usage_months: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **cookie_name** | **str**|  | [optional] 

### Return type

[**UsageMonths**](UsageMonths.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Validation Error |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

# **llm_my_usage_summary**
> UsageSummary llm_my_usage_summary(month=month, cookie_name=cookie_name)

Get my monthly cost, budget and activity

Your cost against your monthly budget, the month-end projection, messages,
tokens and busiest day.

### Example

* Api Key Authentication (APIKeyHeader):

```python
import os
import neuland_hub_sdk
from neuland_hub_sdk.api.usage import Usage
from neuland_hub_sdk.models.usage_summary import UsageSummary
from neuland_hub_sdk.rest import ApiException
from pprint import pprint

# Defining the host is optional and defaults to /api/hub
# See configuration.py for a list of all supported configuration parameters.
configuration = neuland_hub_sdk.Configuration(
    host = "/api/hub"
)

# The client must configure the authentication and authorization parameters
# in accordance with the API server security policy.
# Examples for each auth method are provided below, use the example that
# satisfies your auth use case.

# Configure API key authorization: APIKeyHeader
configuration.api_key['APIKeyHeader'] = os.environ["API_KEY"]

# Uncomment below to setup prefix (e.g. Bearer) for API key, if needed
# configuration.api_key_prefix['APIKeyHeader'] = 'Bearer'


# Enter a context with an instance of the API client
with neuland_hub_sdk.ApiClient(configuration) as api_client:
    # Create an instance of the API class
    api_instance = Usage(api_client)
    month = 'month_example' # str | Month to report on (YYYY-MM, UTC). Defaults to the current month. (optional)
    cookie_name = 'cookie_name_example' # str |  (optional)

    try:
        # Get my monthly cost, budget and activity
        api_response = api_instance.llm_my_usage_summary(month=month, cookie_name=cookie_name)
        print("The response of Usage->llm_my_usage_summary:\n")
        pprint(api_response)
    except Exception as e:
        print("Exception when calling Usage->llm_my_usage_summary: %s\n" % e)
```



### Parameters


Name | Type | Description  | Notes
------------- | ------------- | ------------- | -------------
 **month** | **str**| Month to report on (YYYY-MM, UTC). Defaults to the current month. | [optional] 
 **cookie_name** | **str**|  | [optional] 

### Return type

[**UsageSummary**](UsageSummary.md)

### Authorization

[APIKeyHeader](../README.md#APIKeyHeader), [OAuth2PasswordBearer](../README.md#OAuth2PasswordBearer)

### HTTP request headers

 - **Content-Type**: Not defined
 - **Accept**: application/json

### HTTP response details

| Status code | Description | Response headers |
|-------------|-------------|------------------|
**200** | Successful Response |  -  |
**401** | Missing or invalid authentication. |  -  |
**404** | The current user no longer exists. |  -  |
**422** | Malformed month, or a month that has not started yet. |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to Model list]](../README.md#documentation-for-models) [[Back to README]](../README.md)

