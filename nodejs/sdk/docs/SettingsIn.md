# SettingsIn


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**default_llm_catalog_id** | **string** |  | [optional] [default to undefined]
**guardrails_enabled** | **boolean** |  | [optional] [default to undefined]
**sharepoint_enabled** | **boolean** |  | [optional] [default to undefined]
**sharepoint_allowed_sites** | **Array&lt;string&gt;** |  | [optional] [default to undefined]
**sharepoint_anonymous_links** | **boolean** |  | [optional] [default to undefined]
**sharepoint_external_invites** | **boolean** |  | [optional] [default to undefined]
**inbound_guardrail** | **string** |  | [optional] [default to undefined]
**outbound_guardrail** | **string** |  | [optional] [default to undefined]
**welcome_email_template_id** | **string** |  | [optional] [default to undefined]
**project_member_added_email_template_id** | **string** |  | [optional] [default to undefined]
**system_prompt** | **string** |  | [optional] [default to undefined]
**system_prompt_extension** | **string** |  | [optional] [default to undefined]
**errlog_webhook_url** | **string** |  | [optional] [default to undefined]
**require_email_confirmation** | **boolean** |  | [optional] [default to undefined]
**budget_alert_enabled** | **boolean** |  | [optional] [default to undefined]
**soft_limit_warning_enabled** | **boolean** |  | [optional] [default to undefined]
**document_retention_days** | **number** |  | [optional] [default to undefined]
**chat_retention_days** | **number** |  | [optional] [default to undefined]
**generated_file_downloads_enabled** | **boolean** |  | [optional] [default to undefined]
**spaces_key_budget_usd** | [**SpacesKeyBudgetUsd**](SpacesKeyBudgetUsd.md) |  | [optional] [default to undefined]
**spaces_egress** | **string** |  | [optional] [default to undefined]
**spaces_keep_hosts** | **boolean** | Whether members may keep hosts allowed for their own turns in a chat\&#39;s space. | [optional] [default to true]
**default_language** | **string** |  | [optional] [default to undefined]
**user_level_analytics_enabled** | **boolean** |  | [optional] [default to undefined]
**user_analytics_reveal_names** | **boolean** |  | [optional] [default to undefined]
**ai_image_label_enabled** | **boolean** |  | [optional] [default to undefined]
**spaces_trace_enabled** | **boolean** |  | [optional] [default to undefined]
**web_search_engine** | **string** |  | [optional] [default to undefined]

## Example

```typescript
import { SettingsIn } from '@neulandai/neuland-hub-sdk';

const instance: SettingsIn = {
    default_llm_catalog_id,
    guardrails_enabled,
    sharepoint_enabled,
    sharepoint_allowed_sites,
    sharepoint_anonymous_links,
    sharepoint_external_invites,
    inbound_guardrail,
    outbound_guardrail,
    welcome_email_template_id,
    project_member_added_email_template_id,
    system_prompt,
    system_prompt_extension,
    errlog_webhook_url,
    require_email_confirmation,
    budget_alert_enabled,
    soft_limit_warning_enabled,
    document_retention_days,
    chat_retention_days,
    generated_file_downloads_enabled,
    spaces_key_budget_usd,
    spaces_egress,
    spaces_keep_hosts,
    default_language,
    user_level_analytics_enabled,
    user_analytics_reveal_names,
    ai_image_label_enabled,
    spaces_trace_enabled,
    web_search_engine,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
