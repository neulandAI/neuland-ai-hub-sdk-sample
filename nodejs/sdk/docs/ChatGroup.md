# ChatGroup

A user\'s own named, coloured group of chats in the sidebar. Personal: nobody else sees it, and grouping a chat never changes who can read it. The frontend reads groups over PostgREST; `chat_group_items` holds the chats in them.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**created_at** | **string** | UTC timestamp when the record was created. | [optional] [default to undefined]
**updated_at** | **string** | UTC timestamp when the record was last updated. | [optional] [default to undefined]
**id** | **number** |  | [optional] [default to undefined]
**public_id** | **string** | Public, non-enumerable external identifier for the group. | [optional] [default to undefined]
**creator_user_id** | **number** | ID of the user whose group this is. | [default to undefined]
**name** | **string** | Name of the group; empty for an unnamed one. | [default to undefined]
**color** | **string** | Palette key of the group\&#39;s colour. | [default to undefined]

## Example

```typescript
import { ChatGroup } from '@neulandai/neuland-hub-sdk';

const instance: ChatGroup = {
    created_at,
    updated_at,
    id,
    public_id,
    creator_user_id,
    name,
    color,
};
```

[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)
