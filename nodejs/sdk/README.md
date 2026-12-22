TypeScript/JavaScript client for the **Neuland AI Hub API**: chat, retrieval-augmented document Q&A, assistants, and the surrounding workspace and integration features.

Every request is authenticated with an **API key** sent in the `X-API-KEY`
header. Create one in the Hub under **Settings → API Keys**. API methods take
an object's `public_id` (a UUID). Only the `/v1/read` methods that filter or
look up by a numeric id, and the Query endpoint, use the integer `id`.

Full guides, quickstart and API reference: https://docs.neuland-hub.ai

## @neulandai/neuland-hub-sdk@2.0.0

This generator creates TypeScript/JavaScript client that utilizes [axios](https://github.com/axios/axios). The generated Node module can be used in the following environments:

Environment
* Node.js
* Webpack
* Browserify

Language level
* ES5 - you must have a Promises/A+ library installed
* ES6

Module system
* CommonJS
* ES6 module system

It can be used in both TypeScript and JavaScript. In TypeScript, the definition will be automatically resolved via `package.json`. ([Reference](https://www.typescriptlang.org/docs/handbook/declaration-files/consumption.html))

### Building

To build and compile the typescript sources to javascript use:
```
npm install
npm run build
```

### Consuming

navigate to the folder of your consuming project and run one of the following commands.

_published:_

```
npm install @neulandai/neuland-hub-sdk@2.0.0 --save
```


### Documentation for API Endpoints

All URIs are relative to */api/hub*

Class | Method | HTTP request | Description
------------ | ------------- | ------------- | -------------
*AgentAuthProtocol* | [**v1Answer**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1answer) | **POST** /v1/agent-approvals/{user_code} | Answer an approval request
*AgentAuthProtocol* | [**v1Creations**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1creations) | **GET** /v1/agent-creations | What agents have created
*AgentAuthProtocol* | [**v1Detail**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1detail) | **GET** /v1/agent-approvals/{user_code} | What one approval request is asking for
*AgentAuthProtocol* | [**v1Enable**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1enable) | **POST** /v1/agent-hosts/enable | Turn on agent hosting for yourself
*AgentAuthProtocol* | [**v1Link**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1link) | **POST** /v1/agent-hosts/{public_id}/link | Link a host to yourself
*AgentAuthProtocol* | [**v1ListHosts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1listhosts) | **GET** /v1/agent-hosts | Hosts registered in this tenant
*AgentAuthProtocol* | [**v1Mine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1mine) | **GET** /v1/agents | Agents acting for you
*AgentAuthProtocol* | [**v1RegisterHost**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1registerhost) | **POST** /v1/agent-hosts | Register a host\&#39;s public key
*AgentAuthProtocol* | [**v1RevokeHostById**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1revokehostbyid) | **POST** /v1/agent-hosts/{public_id}/revoke | Revoke a host and every agent under it
*AgentAuthProtocol* | [**v1RevokeMine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1revokemine) | **POST** /v1/agents/{agent_id}/revoke | Stop one of your agents
*AgentAuthProtocol* | [**v1TenantAgents**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1tenantagents) | **GET** /v1/agent-directory | The agents of the caller\&#39;s tenant
*AgentAuthProtocol* | [**v1Unlink**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1unlink) | **POST** /v1/agent-hosts/{public_id}/unlink | Unlink a host from yourself
*AgentAuthProtocol* | [**v1Waiting**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentAuthProtocol.md#v1waiting) | **GET** /v1/agent-approvals | Approval requests waiting on the caller
*Alert* | [**alertsBudgetForecast**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertsbudgetforecast) | **GET** /alerts/budgets/forecast | Forecast the tenant\&#39;s month-end spend from its current run rate
*Alert* | [**alertsBudgetSummary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertsbudgetsummary) | **GET** /alerts/budgets/summary | Get the tenant\&#39;s current-month budget summary
*Alert* | [**alertsCancelTopUp**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertscanceltopup) | **POST** /alerts/budgets/top-ups/{top_up_id}/cancel | Cancel a budget top-up
*Alert* | [**alertsCreateAlert**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertscreatealert) | **POST** /alerts/ | Create a budget alert
*Alert* | [**alertsCreateTopUp**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertscreatetopup) | **POST** /alerts/budgets/top-ups | Add a budget top-up for the current month
*Alert* | [**alertsDeleteAlert**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertsdeletealert) | **DELETE** /alerts/{alert_id} | Delete a budget alert
*Alert* | [**alertsUpdateAlert**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Alert.md#alertsupdatealert) | **PATCH** /alerts/{alert_id} | Update a budget alert
*ApiKey* | [**apiCreateKey**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKey.md#apicreatekey) | **POST** /api/key/ | Create an API key
*ApiKey* | [**apiRevokeApiKey**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKey.md#apirevokeapikey) | **PATCH** /api/key/revoke/{api_key_id} | Revoke an API key
*AppRead* | [**v1GetApp**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AppRead.md#v1getapp) | **GET** /v1/read/apps/{public_id} | One app, if the caller may read it
*AppRead* | [**v1ListApps**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AppRead.md#v1listapps) | **GET** /v1/read/apps | List the apps the caller may read
*Application* | [**applicationsUpdateGroupMembership**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Application.md#applicationsupdategroupmembership) | **PUT** /applications/group/access | Set application access for a user group
*Application* | [**applicationsUpdateUserMembership**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Application.md#applicationsupdateusermembership) | **PUT** /applications/user/access | Set application access for users
*ApplicationMarketplace* | [**applicationAddTagToCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationMarketplace.md#applicationaddtagtocatalog) | **POST** /marketplace/application/catalog/{catalog_id}/tags/{tag_id} | Attach a tag to a marketplace application
*ApplicationMarketplace* | [**applicationInstallFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationMarketplace.md#applicationinstallfromcatalog) | **POST** /marketplace/application/catalog/{catalog_id}/install | Install a marketplace application into the caller\&#39;s tenant
*ApplicationMarketplace* | [**applicationRemoveTagFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationMarketplace.md#applicationremovetagfromcatalog) | **DELETE** /marketplace/application/catalog/{catalog_id}/tags/{tag_id} | Detach a tag from a marketplace application
*ApplicationMarketplace* | [**applicationUninstallFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationMarketplace.md#applicationuninstallfromcatalog) | **DELETE** /marketplace/application/catalog/{catalog_id}/install | Uninstall a marketplace application for the caller
*Artifacts* | [**v1ArtifactAccess**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1artifactaccess) | **GET** /v1/artifacts/{artifact_id}/access | Who an artifact is shared with
*Artifacts* | [**v1ArtifactGranteeCandidates**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1artifactgranteecandidates) | **GET** /v1/artifacts/grantee-candidates | Who an artifact can be shared with: the tenant\&#39;s users, groups and the tenant
*Artifacts* | [**v1GrantArtifactAccess**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1grantartifactaccess) | **PUT** /v1/artifacts/{artifact_id}/access/{grantee_id} | Share an artifact with a user, a group or the whole tenant
*Artifacts* | [**v1ListArtifactVersions**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1listartifactversions) | **GET** /v1/artifacts/{artifact_id}/versions | Every publication of an artifact
*Artifacts* | [**v1ListArtifacts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1listartifacts) | **GET** /v1/artifacts | Artifacts the caller can read; &#x60;space_id&#x60; narrows to one chat
*Artifacts* | [**v1ListMyArtifacts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1listmyartifacts) | **GET** /v1/artifacts/mine | What the caller has published
*Artifacts* | [**v1ListSharedArtifacts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1listsharedartifacts) | **GET** /v1/artifacts/shared | Artifacts somebody else shared with the caller
*Artifacts* | [**v1PreviewArtifact**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1previewartifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/preview | A published office file as the PDF its chat shows
*Artifacts* | [**v1PublishArtifact**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1publishartifact) | **POST** /v1/spaces/{space_id}/artifacts | Publish a workspace file into Hub storage
*Artifacts* | [**v1ReadArtifact**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1readartifact) | **GET** /v1/artifacts/{artifact_id}/{version_id}/content | A published version\&#39;s bytes
*Artifacts* | [**v1RenameArtifact**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1renameartifact) | **PATCH** /v1/artifacts/{artifact_id}/title | Name an artifact
*Artifacts* | [**v1RevokeArtifactAccess**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1revokeartifactaccess) | **DELETE** /v1/artifacts/{artifact_id}/access/{grantee_id} | Un-share an artifact from one grantee
*Artifacts* | [**v1RevokeArtifactLineage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Artifacts.md#v1revokeartifactlineage) | **DELETE** /v1/artifacts/{artifact_id} | Take an artifact down, every version of it
*Assistant* | [**assistantsAddLibraryToAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsaddlibrarytoassistant) | **POST** /assistants/{assistant_id}/libraries/{library_id} | Add a library to an assistant (agent)
*Assistant* | [**assistantsAddMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsaddmembers) | **POST** /assistants/{assistant_id}/members | Add members to an assistant (agent)
*Assistant* | [**assistantsAddTagToAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsaddtagtoassistant) | **POST** /assistants/{assistant_id}/tags/{tag_id} | Add a tag to an assistant (agent)
*Assistant* | [**assistantsAddToolToAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsaddtooltoassistant) | **POST** /assistants/{assistant_id}/tools/{tool_id} | Add a tool to an assistant (agent)
*Assistant* | [**assistantsConvertAssistantToTool**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsconvertassistanttotool) | **POST** /assistants/{assistant_id}/tool | Make an assistant (agent) consultable from your own chats
*Assistant* | [**assistantsCreateAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantscreateassistant) | **POST** /assistants/ | Create an assistant (agent)
*Assistant* | [**assistantsDeleteAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsdeleteassistant) | **DELETE** /assistants/{assistant_id} | Delete an assistant (agent)
*Assistant* | [**assistantsDeleteMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsdeletemembers) | **DELETE** /assistants/{assistant_id}/members | Remove members from an assistant (agent)
*Assistant* | [**assistantsDuplicateAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsduplicateassistant) | **POST** /assistants/{assistant_id}/duplicate | Duplicate an assistant (agent)
*Assistant* | [**assistantsJoinAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsjoinassistant) | **POST** /assistants/{assistant_id}/membership | Join a community assistant (agent)
*Assistant* | [**assistantsLeaveAssitant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsleaveassitant) | **DELETE** /assistants/{assistant_id}/remove/me | Leave an assistant (agent)
*Assistant* | [**assistantsMyMemberships**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsmymemberships) | **GET** /assistants/my-memberships | The caller\&#39;s own assistant memberships
*Assistant* | [**assistantsRemoveAssistantAsTool**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsremoveassistantastool) | **DELETE** /assistants/{assistant_id}/tool | Stop the assistant (agent) being consultable from your chats
*Assistant* | [**assistantsRemoveLibraryFromAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsremovelibraryfromassistant) | **DELETE** /assistants/{assistant_id}/libraries/{library_id} | Remove a library from an assistant (agent)
*Assistant* | [**assistantsRemoveMember**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsremovemember) | **DELETE** /assistants/{assistant_id}/members/{user_id} | Remove a single member from an assistant (agent)
*Assistant* | [**assistantsRemoveTagFromAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsremovetagfromassistant) | **DELETE** /assistants/{assistant_id}/tags/{tag_id} | Remove a tag from an assistant (agent)
*Assistant* | [**assistantsRemoveToolFromAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsremovetoolfromassistant) | **DELETE** /assistants/{assistant_id}/tools/{tool_id} | Remove a tool from an assistant (agent)
*Assistant* | [**assistantsRestoreAssistantVersion**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsrestoreassistantversion) | **POST** /assistants/{assistant_id}/versions/{version}/restore | Restore an assistant (agent) version
*Assistant* | [**assistantsSubmitAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantssubmitassistant) | **POST** /assistants/submit | Create an assistant (agent) with attachments
*Assistant* | [**assistantsUpdateAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsupdateassistant) | **PATCH** /assistants/{assistant_id} | Update an assistant (agent)
*Assistant* | [**assistantsUpdateAssistantGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsupdateassistantgroups) | **PUT** /assistants/{assistant_id}/groups | Set assistant (agent) group access
*Assistant* | [**assistantsUpdateAssistantVisibility**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md#assistantsupdateassistantvisibility) | **PATCH** /assistants/{assistant_id}/visibility | Set assistant (agent) visibility
*AssistantMarketplace* | [**assistantGetCatalogModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#assistantgetcatalogmodel) | **GET** /marketplace/assistant/catalog/{catalog_id}/model | Show the model a catalog agent brings and whether install keeps it
*AssistantMarketplace* | [**marketplaceAddTagToCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#marketplaceaddtagtocatalog) | **POST** /marketplace/assistant/catalog/{catalog_id}/tags/{tag_id} | Add Tag To Catalog
*AssistantMarketplace* | [**marketplaceInstallFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#marketplaceinstallfromcatalog) | **POST** /marketplace/assistant/catalog/{catalog_id}/install | Install From Catalog
*AssistantMarketplace* | [**marketplaceListTools**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#marketplacelisttools) | **GET** /marketplace/assistant/catalog/{catalog_id}/tools | List Tools
*AssistantMarketplace* | [**marketplaceRemoveTagFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#marketplaceremovetagfromcatalog) | **DELETE** /marketplace/assistant/catalog/{catalog_id}/tags/{tag_id} | Remove Tag From Catalog
*AssistantMarketplace* | [**marketplaceUninstallFromCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMarketplace.md#marketplaceuninstallfromcatalog) | **DELETE** /marketplace/assistant/catalog/{catalog_id}/install | Uninstall From Catalog
*AssistantRead* | [**v1AssistantGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1assistantgroups) | **GET** /v1/read/assistants/{public_id}/groups | The assistant\&#39;s group grants
*AssistantRead* | [**v1AssistantMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1assistantmembers) | **GET** /v1/read/assistants/{public_id}/members | The assistant\&#39;s user members
*AssistantRead* | [**v1AssistantVersions**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1assistantversions) | **GET** /v1/read/assistants/{public_id}/versions | The assistant\&#39;s version history
*AssistantRead* | [**v1GetAssistant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1getassistant) | **GET** /v1/read/assistants/{public_id} | One assistant, if the caller may read it
*AssistantRead* | [**v1ListAssistants**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1listassistants) | **GET** /v1/read/assistants | List the assistants the caller may read
*AssistantRead* | [**v1MyMemberships**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1mymemberships) | **GET** /v1/read/assistants/my-memberships | The caller\&#39;s own assistant memberships
*AssistantRead* | [**v1RecentlyUsed**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantRead.md#v1recentlyused) | **GET** /v1/read/assistants/recently-used | Assistants the caller chatted with lately
*Auth* | [**authExchangeToken**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authexchangetoken) | **POST** /auth/exchange/token | Exchange for a service token
*Auth* | [**authGetEntraGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authgetentragroup) | **GET** /auth/entra/groups/{group_id} | Get an Entra directory group
*Auth* | [**authGetEntraGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authgetentragroups) | **GET** /auth/entra/groups | Get Entra group names
*Auth* | [**authLogin**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authlogin) | **POST** /auth/token | Log in, or redeem a device grant
*Auth* | [**authSearchEntraGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authsearchentragroups) | **GET** /auth/entra/groups/search | Search Entra directory groups
*Auth* | [**authStartDeviceSignIn**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Auth.md#authstartdevicesignin) | **POST** /auth/device | Start a device sign-in
*AuthConnector* | [**authGetCredentialTemplate**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authgetcredentialtemplate) | **GET** /auth/connectors/{connector_id}/credential/template | Get connector credential template
*AuthConnector* | [**authListConnectorStatus**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authlistconnectorstatus) | **GET** /auth/connectors/status | List connector status
*AuthConnector* | [**authRemoveAdminCredential**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authremoveadmincredential) | **DELETE** /auth/connectors/{connector_id}/credential/admin | Remove the tenant-wide connector credential
*AuthConnector* | [**authRevokeConsent**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authrevokeconsent) | **DELETE** /auth/connectors/{connector_id}/consent | Revoke connector consent
*AuthConnector* | [**authSetAdminCredential**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authsetadmincredential) | **PUT** /auth/connectors/{connector_id}/credential/admin | Set the tenant-wide connector credential
*AuthConnector* | [**authSetUserCredential**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AuthConnector.md#authsetusercredential) | **PUT** /auth/connectors/{connector_id}/credential/user | Set the caller\&#39;s connector credential
*Category* | [**categoriesListCategories**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Category.md#categorieslistcategories) | **GET** /categories/ | List categories
*Chat* | [**chatgroupsAddChatToGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatgroupsaddchattogroup) | **PUT** /chat-groups/{group_id}/items/{chat_id} | Put a chat in a chat group
*Chat* | [**chatgroupsCreateChatGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatgroupscreatechatgroup) | **POST** /chat-groups | Create a chat group
*Chat* | [**chatgroupsDeleteChatGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatgroupsdeletechatgroup) | **DELETE** /chat-groups/{group_id} | Ungroup: delete a chat group and keep its chats
*Chat* | [**chatgroupsRemoveChatFromGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatgroupsremovechatfromgroup) | **DELETE** /chat-groups/{group_id}/items/{chat_id} | Take a chat out of a chat group
*Chat* | [**chatgroupsUpdateChatGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatgroupsupdatechatgroup) | **PATCH** /chat-groups/{group_id} | Rename or recolour a chat group
*Chat* | [**chatsAddLibraryToChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsaddlibrarytochat) | **POST** /chats/{chat_id}/libraries/{library_id} | Add a library to a chat
*Chat* | [**chatsCancelMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatscancelmessage) | **POST** /chats/{chat_id}/cancel | Cancel in-progress generation
*Chat* | [**chatsConvertChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsconvertchat) | **GET** /chats/{chat_id}/convert | Export a whole chat as a document
*Chat* | [**chatsDeactivateDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsdeactivatedocuments) | **POST** /chats/{chat_id}/inactive-documents | Deactivate documents in a chat
*Chat* | [**chatsExemptChatFromRetention**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsexemptchatfromretention) | **PUT** /chats/{chat_id}/retention-exempt | Never delete a chat for inactivity
*Chat* | [**chatsListChatMessageTurns**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatslistchatmessageturns) | **GET** /chats/{chat_id}/turns | List message turns for a chat
*Chat* | [**chatsMoveChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsmovechat) | **POST** /chats/{chat_id}/move | Move a chat into a project
*Chat* | [**chatsRemoveChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsremovechat) | **DELETE** /chats/{chat_id} | Delete a chat
*Chat* | [**chatsRemoveInactiveDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsremoveinactivedocuments) | **DELETE** /chats/{chat_id}/inactive-documents | Reactivate documents in a chat
*Chat* | [**chatsRemoveLibraryFromChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsremovelibraryfromchat) | **DELETE** /chats/{chat_id}/libraries/{library_id} | Remove a library from a chat
*Chat* | [**chatsSetChatConsult**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatssetchatconsult) | **POST** /chats/{chat_id}/consult | Turn consulting the caller\&#39;s agents on or off for a chat
*Chat* | [**chatsSetChatModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatssetchatmodel) | **POST** /chats/{chat_id}/model | Change the model of a chat
*Chat* | [**chatsSummerizeChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatssummerizechat) | **GET** /chats/{chat_id}/summary | Summarize a chat
*Chat* | [**chatsUnexemptChatFromRetention**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsunexemptchatfromretention) | **DELETE** /chats/{chat_id}/retention-exempt | Let chat retention apply to a chat again
*Chat* | [**chatsUpdateChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md#chatsupdatechat) | **PATCH** /chats/{chat_id} | Update a chat
*ChatRead* | [**v1GetChat**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatRead.md#v1getchat) | **GET** /v1/read/chats/{public_id} | One chat, if the caller may read it
*ChatRead* | [**v1GetChatById**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatRead.md#v1getchatbyid) | **GET** /v1/read/chats/by-id/{chat_id} | Resolve a chat by its numeric id
*ChatRead* | [**v1ListChats**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatRead.md#v1listchats) | **GET** /v1/read/chats | List the chats the caller may read
*ChatRead* | [**v1ListInactiveDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatRead.md#v1listinactivedocuments) | **GET** /v1/read/chats/{public_id}/inactive-documents | Documents marked inactive in this chat
*ChatRead* | [**v1ListMessages**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatRead.md#v1listmessages) | **GET** /v1/read/chats/{public_id}/messages | The chat transcript, incrementally
*CompanyTemplate* | [**companytemplatesListCompanyTemplates**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplate.md#companytemplateslistcompanytemplates) | **GET** /company-templates | List the organization\&#39;s company templates
*CompanyTemplate* | [**companytemplatesReadCompanyTemplateNotes**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplate.md#companytemplatesreadcompanytemplatenotes) | **GET** /company-templates/{file_type}/notes | The house style published with a company template
*CompanyTemplate* | [**companytemplatesReadCompanyTemplatePreview**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplate.md#companytemplatesreadcompanytemplatepreview) | **GET** /company-templates/{file_type}/preview | One sample slide or page of a company template
*CompanyTemplate* | [**companytemplatesRemoveCompanyTemplate**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplate.md#companytemplatesremovecompanytemplate) | **POST** /company-templates/{file_type}/removal | Remove a company template
*CompanyTemplate* | [**companytemplatesSetUpCompanyTemplate**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplate.md#companytemplatessetupcompanytemplate) | **POST** /company-templates/{file_type}/setup | Set up or replace a company template
*Corpus* | [**v1ListCollections**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Corpus.md#v1listcollections) | **GET** /v1/retrieval/collections | List the corpus collections the caller may read
*Corpus* | [**v1Search**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Corpus.md#v1search) | **POST** /v1/retrieval/search | Search the corpus knowledge base for relevant chunks
*CustomConnector* | [**customconnectorsCreateCustomConnectors**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnector.md#customconnectorscreatecustomconnectors) | **POST** /custom-connectors/ | Add one or more custom MCPs
*CustomConnector* | [**customconnectorsDeleteCustomConnector**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnector.md#customconnectorsdeletecustomconnector) | **DELETE** /custom-connectors/{public_id} | Delete a custom MCP
*CustomConnector* | [**customconnectorsDetectCustomConnector**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnector.md#customconnectorsdetectcustomconnector) | **POST** /custom-connectors/detect | Detect how an MCP server wants to be signed in to
*CustomConnector* | [**customconnectorsListCustomConnectors**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnector.md#customconnectorslistcustomconnectors) | **GET** /custom-connectors/ | List the custom MCPs I can use or manage
*CustomConnector* | [**customconnectorsUpdateCustomConnector**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnector.md#customconnectorsupdatecustomconnector) | **PATCH** /custom-connectors/{public_id} | Edit a custom MCP: its name, description, connection, switch, approval or trust, or tell it who signs in
*Default* | [**versionVersion**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Default.md#versionversion) | **GET** /version | Version
*Document* | [**documentsCompleteUpload**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentscompleteupload) | **POST** /documents/uploads/{write_id}/complete | Complete a direct upload
*Document* | [**documentsCopyDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentscopydocuments) | **POST** /documents/copy | Copy documents
*Document* | [**documentsDeleteChatDocument**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsdeletechatdocument) | **DELETE** /documents/{document_id} | Delete a document
*Document* | [**documentsDeleteDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsdeletedocuments) | **DELETE** /documents | Delete documents in bulk
*Document* | [**documentsDocumentUsage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsdocumentusage) | **POST** /documents/usage | Document counts and storage bytes by dimension
*Document* | [**documentsGetFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsgetfile) | **GET** /documents/{document_id} | Download a document
*Document* | [**documentsGetText**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsgettext) | **GET** /documents/{document_id}/text | Get a document\&#39;s extracted text
*Document* | [**documentsImportDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsimportdocuments) | **POST** /documents/import | Import documents from a connected source
*Document* | [**documentsMintUploadUrls**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsmintuploadurls) | **POST** /documents/upload-urls | Mint direct upload URLs
*Document* | [**documentsRetryDocument**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsretrydocument) | **POST** /documents/{document_id}/retry | Retry document processing
*Document* | [**documentsUnimportDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsunimportdocuments) | **DELETE** /documents/import | Remove imported documents
*Document* | [**documentsUploadDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md#documentsuploaddocuments) | **POST** /documents | Upload documents
*DocumentRead* | [**v1ListDocuments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentRead.md#v1listdocuments) | **GET** /v1/read/documents | List the documents the caller may read
*Dropbox* | [**dropboxCapabilities**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxcapabilities) | **GET** /integrations/dropbox/capabilities | Get data source capabilities
*Dropbox* | [**dropboxGetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxgetiteminfo) | **GET** /integrations/dropbox/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*Dropbox* | [**dropboxGetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxgetuserinfo) | **GET** /integrations/dropbox/me | Get connected user profile
*Dropbox* | [**dropboxIsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxisconnected) | **GET** /integrations/dropbox/connected | Check connection status
*Dropbox* | [**dropboxListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxlistchildren) | **GET** /integrations/dropbox/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*Dropbox* | [**dropboxListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxlistdrives) | **GET** /integrations/dropbox/sites/{site_id}/drives | List drives in a site
*Dropbox* | [**dropboxListRoots**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Dropbox.md#dropboxlistroots) | **GET** /integrations/dropbox/roots | List top-level browse entries
*Favorite* | [**favoritesAddFavorite**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Favorite.md#favoritesaddfavorite) | **PUT** /favorites/{item_type}/{item_id} | Star an item
*Favorite* | [**favoritesRemoveFavorite**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Favorite.md#favoritesremovefavorite) | **DELETE** /favorites/{item_type}/{item_id} | Unstar an item
*FavoriteRead* | [**v1ListFavorites**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FavoriteRead.md#v1listfavorites) | **GET** /v1/read/favorites | List the caller\&#39;s favourites
*FeatureFlag* | [**featureClearTenantFeatureFlag**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FeatureFlag.md#featurecleartenantfeatureflag) | **DELETE** /feature/flags/tenants/{tenant_id}/{flag_key} | Clear a tenant\&#39;s feature-flag override
*FeatureFlag* | [**featureListTenantFeatureFlags**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FeatureFlag.md#featurelisttenantfeatureflags) | **GET** /feature/flags/tenants/{tenant_id} | List effective feature flags for a tenant
*FeatureFlag* | [**featureSetTenantFeatureFlag**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FeatureFlag.md#featuresettenantfeatureflag) | **PUT** /feature/flags/tenants/{tenant_id}/{flag_key} | Set a tenant\&#39;s feature-flag override
*Files* | [**filesDownloadFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Files.md#filesdownloadfile) | **GET** /files/{file_id} | Download a file
*Files* | [**filesPresignedFileUrl**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Files.md#filespresignedfileurl) | **GET** /files/{file_id}/url | Get a short-lived direct download URL for a file
*GoogleDrive* | [**googledriveCapabilities**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivecapabilities) | **GET** /integrations/googledrive/capabilities | Get data source capabilities
*GoogleDrive* | [**googledriveGetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivegetiteminfo) | **GET** /integrations/googledrive/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*GoogleDrive* | [**googledriveGetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivegetuserinfo) | **GET** /integrations/googledrive/me | Get connected user profile
*GoogleDrive* | [**googledriveIsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledriveisconnected) | **GET** /integrations/googledrive/connected | Check connection status
*GoogleDrive* | [**googledriveListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivelistchildren) | **GET** /integrations/googledrive/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*GoogleDrive* | [**googledriveListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivelistdrives) | **GET** /integrations/googledrive/sites/{site_id}/drives | List drives in a site
*GoogleDrive* | [**googledriveListRoots**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GoogleDrive.md#googledrivelistroots) | **GET** /integrations/googledrive/roots | List top-level browse entries
*Invitation* | [**invitationsCreateInvitations**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Invitation.md#invitationscreateinvitations) | **POST** /invitations/ | Create invitations
*Invitation* | [**invitationsResendInvitation**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Invitation.md#invitationsresendinvitation) | **POST** /invitations/{invitation_id}/resend | Resend an invitation
*Invitation* | [**invitationsRevokeInvitation**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Invitation.md#invitationsrevokeinvitation) | **POST** /invitations/{invitation_id}/revoke | Revoke an invitation
*Library* | [**librariesAddLibraryMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesaddlibrarymembers) | **POST** /libraries/{library_id}/members | Add library members
*Library* | [**librariesDeleteLibrary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesdeletelibrary) | **DELETE** /libraries/{library_id} | Delete a library
*Library* | [**librariesLeaveLibrary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesleavelibrary) | **DELETE** /libraries/{library_id}/remove/me | Leave a library
*Library* | [**librariesNewLibrary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesnewlibrary) | **POST** /libraries/ | Create a library
*Library* | [**librariesRemoveLibraryMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesremovelibrarymembers) | **DELETE** /libraries/{library_id}/members | Remove library members
*Library* | [**librariesRemoveSingleMember**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesremovesinglemember) | **DELETE** /libraries/{library_id}/members/{user_id} | Remove a library member
*Library* | [**librariesUpdateLibrary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesupdatelibrary) | **PATCH** /libraries/{library_id} | Update a library
*Library* | [**librariesUpdateLibraryGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#librariesupdatelibrarygroups) | **PUT** /libraries/{library_id}/groups | Set library group access
*Library* | [**libraryfoldersCreateFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#libraryfolderscreatefolder) | **POST** /library-folders | Create a library folder
*Library* | [**libraryfoldersDeleteFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#libraryfoldersdeletefolder) | **DELETE** /library-folders/{folder_id} | Delete a library folder
*Library* | [**libraryfoldersFileItem**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#libraryfoldersfileitem) | **PUT** /library-folders/{folder_id}/items/{item_id} | File a library in a library folder
*Library* | [**libraryfoldersUnfileItem**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#libraryfoldersunfileitem) | **DELETE** /library-folders/{folder_id}/items/{item_id} | Take a library out of a library folder
*Library* | [**libraryfoldersUpdateFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md#libraryfoldersupdatefolder) | **PATCH** /library-folders/{folder_id} | Rename a library folder or change who sees it
*LibraryRead* | [**v1GetLibrary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryRead.md#v1getlibrary) | **GET** /v1/read/libraries/{public_id} | One library, if the caller may read it
*LibraryRead* | [**v1ListLibraries**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryRead.md#v1listlibraries) | **GET** /v1/read/libraries | List the libraries the caller may read
*Llm* | [**llmAgentUsage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmagentusage) | **POST** /llm/usage/agents | Usage per agent with sessions, users and names
*Llm* | [**llmApiKeyInventory**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmapikeyinventory) | **POST** /llm/usage/api/keys | API key inventory with idleness and expiry flags
*Llm* | [**llmCostMovers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmcostmovers) | **POST** /llm/insights/movers | Biggest cost movers and the most-expensive model vs the prior period
*Llm* | [**llmGetCost**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmgetcost) | **POST** /llm/cost | [Deprecated] LLM cost metrics — superseded by POST /llm/usage
*Llm* | [**llmGetUsageCosts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmgetusagecosts) | **POST** /llm/services/cost | [Deprecated] External service usage costs — superseded by POST /llm/usage
*Llm* | [**llmLlmTotalTokens**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmllmtotaltokens) | **POST** /llm/tokens | [Deprecated] Token usage metrics — superseded by POST /llm/usage
*Llm* | [**llmMessageTokens**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmmessagetokens) | **POST** /llm/usage/messages | Token usage aggregated across messages (avg tokens per message)
*Llm* | [**llmSubtenantUsage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmsubtenantusage) | **POST** /llm/usage/subtenants | Usage rolled up across a parent tenant and its direct children
*Llm* | [**llmUsageExport**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmusageexport) | **POST** /llm/usage/export | Usage aggregation as a CSV download
*Llm* | [**llmUsageQuery**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmusagequery) | **POST** /llm/usage | Unified usage aggregation (cost/tokens/requests by dimension)
*Llm* | [**llmUtilization**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Llm.md#llmutilization) | **POST** /llm/insights/utilization | Idle assistants and license utilization
*MemberRead* | [**v1ListMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MemberRead.md#v1listmembers) | **GET** /v1/read/{object_type}/{object_id}/members | List an object\&#39;s members with their tiers
*Message* | [**messagesAnswerSharedQuestion**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesanswersharedquestion) | **PUT** /messages/{message_id}/hil/answers/{index} | Answer one question of a pause shared by everyone in the chat
*Message* | [**messagesContinueMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagescontinuemessage) | **POST** /messages/{message_id}/continue | Continue a truncated assistant message
*Message* | [**messagesConvertMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesconvertmessage) | **GET** /messages/{message_id}/convert | Convert a message to a document
*Message* | [**messagesCreateMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagescreatemessage) | **POST** /messages/ | Create a message
*Message* | [**messagesGetMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesgetmessage) | **GET** /messages/{message_id} | Get a message
*Message* | [**messagesGetMessageTurn**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesgetmessageturn) | **GET** /messages/{message_id}/turn | Get all step-messages for a turn
*Message* | [**messagesRephraseMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesrephrasemessage) | **GET** /messages/{message_id}/rephrase | Rephrase a message
*Message* | [**messagesResumeMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagesresumemessage) | **POST** /messages/{message_id}/hil | Resume a turn awaiting approval or user input
*Message* | [**messagesSubmitMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagessubmitmessage) | **POST** /messages/submit | Submit a message with attachments
*Message* | [**messagesTranslateMessage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Message.md#messagestranslatemessage) | **GET** /messages/{message_id}/translate | Translate a message
*ModelApi* | [**v1ChatCompletions**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelApi.md#v1chatcompletions) | **POST** /v1/chat/completions | Create a chat completion
*ModelApi* | [**v1ListModels**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelApi.md#v1listmodels) | **GET** /v1/models | List the models the API key may call
*Nextcloud* | [**nextcloudCapabilities**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudcapabilities) | **GET** /integrations/nextcloud/capabilities | Get data source capabilities
*Nextcloud* | [**nextcloudGetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudgetiteminfo) | **GET** /integrations/nextcloud/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*Nextcloud* | [**nextcloudGetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudgetuserinfo) | **GET** /integrations/nextcloud/me | Get connected user profile
*Nextcloud* | [**nextcloudIsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudisconnected) | **GET** /integrations/nextcloud/connected | Check connection status
*Nextcloud* | [**nextcloudListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudlistchildren) | **GET** /integrations/nextcloud/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*Nextcloud* | [**nextcloudListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudlistdrives) | **GET** /integrations/nextcloud/sites/{site_id}/drives | List drives in a site
*Nextcloud* | [**nextcloudListRoots**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Nextcloud.md#nextcloudlistroots) | **GET** /integrations/nextcloud/roots | List top-level browse entries
*Notification* | [**v1GetTenantEmailDelay**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Notification.md#v1gettenantemaildelay) | **GET** /v1/notifications/tenant-email-delay | Get Tenant Email Delay
*Notification* | [**v1GetTenantPreferences**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Notification.md#v1gettenantpreferences) | **GET** /v1/notifications/tenant-preferences | Get Tenant Preferences
*Notification* | [**v1PutTenantEmailDelay**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Notification.md#v1puttenantemaildelay) | **PUT** /v1/notifications/tenant-email-delay | Put Tenant Email Delay
*Notification* | [**v1PutTenantPreferences**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Notification.md#v1puttenantpreferences) | **PUT** /v1/notifications/tenant-preferences | Put Tenant Preferences
*OneDrive* | [**onedriveCapabilities**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivecapabilities) | **GET** /integrations/onedrive/capabilities | Get data source capabilities
*OneDrive* | [**onedriveGetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivegetiteminfo) | **GET** /integrations/onedrive/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*OneDrive* | [**onedriveGetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivegetuserinfo) | **GET** /integrations/onedrive/me | Get connected user profile
*OneDrive* | [**onedriveIsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedriveisconnected) | **GET** /integrations/onedrive/connected | Check connection status
*OneDrive* | [**onedriveListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivelistchildren) | **GET** /integrations/onedrive/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*OneDrive* | [**onedriveListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivelistdrives) | **GET** /integrations/onedrive/sites/{site_id}/drives | List drives in a site
*OneDrive* | [**onedriveListRoots**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OneDrive.md#onedrivelistroots) | **GET** /integrations/onedrive/roots | List top-level browse entries
*Project* | [**projectsAddLibraryToProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsaddlibrarytoproject) | **POST** /projects/{project_id}/libraries/{library_id} | Add a library to a project
*Project* | [**projectsAddMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsaddmembers) | **POST** /projects/{project_id}/members | Add members to a project
*Project* | [**projectsCreateProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectscreateproject) | **POST** /projects/ | Create a project
*Project* | [**projectsDeleteMember**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsdeletemember) | **DELETE** /projects/{project_id}/members/{user_id} | Remove a member from a project
*Project* | [**projectsDeleteMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsdeletemembers) | **DELETE** /projects/{project_id}/members | Remove members from a project
*Project* | [**projectsDeleteProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsdeleteproject) | **DELETE** /projects/{project_id} | Delete a project
*Project* | [**projectsIsProjectNameFree**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsisprojectnamefree) | **GET** /projects/available | Check if a project name is free
*Project* | [**projectsLeaveProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsleaveproject) | **DELETE** /projects/{project_id}/remove/me | Leave a project
*Project* | [**projectsRemoveLibraryFromProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsremovelibraryfromproject) | **DELETE** /projects/{project_id}/libraries/{library_id} | Remove a library from a project
*Project* | [**projectsUpdateProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsupdateproject) | **PATCH** /projects/{project_id} | Update a project
*Project* | [**projectsUpdateProjectGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md#projectsupdateprojectgroups) | **PUT** /projects/{project_id}/groups | Set project group access
*ProjectRead* | [**v1GetProject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectRead.md#v1getproject) | **GET** /v1/read/projects/{public_id} | One project, if the caller may read it
*ProjectRead* | [**v1ListProjects**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectRead.md#v1listprojects) | **GET** /v1/read/projects | List the projects the caller may read
*Prompt* | [**promptfoldersCreateFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptfolderscreatefolder) | **POST** /prompt-folders | Create a prompt folder
*Prompt* | [**promptfoldersDeleteFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptfoldersdeletefolder) | **DELETE** /prompt-folders/{folder_id} | Delete a prompt folder
*Prompt* | [**promptfoldersFileItem**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptfoldersfileitem) | **PUT** /prompt-folders/{folder_id}/items/{item_id} | File a prompt in a prompt folder
*Prompt* | [**promptfoldersUnfileItem**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptfoldersunfileitem) | **DELETE** /prompt-folders/{folder_id}/items/{item_id} | Take a prompt out of a prompt folder
*Prompt* | [**promptfoldersUpdateFolder**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptfoldersupdatefolder) | **PATCH** /prompt-folders/{folder_id} | Rename a prompt folder or change who sees it
*Prompt* | [**promptsCreatePrompt**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptscreateprompt) | **POST** /prompts/ | Create a prompt
*Prompt* | [**promptsDeletePrompt**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptsdeleteprompt) | **DELETE** /prompts/{prompt_id} | Delete a prompt
*Prompt* | [**promptsOptimizePrompt**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptsoptimizeprompt) | **POST** /prompts/optimize | Optimize a prompt
*Prompt* | [**promptsUpdatePrompt**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptsupdateprompt) | **PATCH** /prompts/{prompt_id} | Update a prompt
*Prompt* | [**promptsUpdatePromptGroups**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md#promptsupdatepromptgroups) | **PUT** /prompts/{prompt_id}/groups | Set prompt group access
*PromptRead* | [**v1ListPrompts**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptRead.md#v1listprompts) | **GET** /v1/read/prompts | List the prompts the caller may read
*Query* | [**queryQuery**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Query.md#queryquery) | **GET** /query/{path} | Proxy a PostgREST query
*Query* | [**queryQueryRpc**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Query.md#queryqueryrpc) | **GET** /query/rpc/{path} | Proxy a PostgREST RPC call
*Rating* | [**ratingsRemove**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Rating.md#ratingsremove) | **DELETE** /ratings/{rateable_type}/{rateable_id} | Delete a rating
*Rating* | [**ratingsUpsert**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Rating.md#ratingsupsert) | **POST** /ratings/ | Upsert a rating
*Reads* | [**v1ListRoutineApprovals**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Reads.md#v1listroutineapprovals) | **GET** /v1/read/routine-approvals | Pending approvals the caller may see
*Reads* | [**v1ListRoutineRuns**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Reads.md#v1listroutineruns) | **GET** /v1/read/routine-runs | A readable routine\&#39;s runs, newest first
*Reads* | [**v1ListRoutines**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Reads.md#v1listroutines) | **GET** /v1/read/routines | The routines the caller may read
*ResourceAccess* | [**accessGetUserAccess**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResourceAccess.md#accessgetuseraccess) | **GET** /access/user/{user_id} | Effective access for a user, and where it comes from
*ResourceAccess* | [**accessRevokeUserGrant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResourceAccess.md#accessrevokeusergrant) | **DELETE** /access/user/{user_id}/grants/{kind}/{item_id} | Revoke one direct grant from a user
*ResourceAccess* | [**accessSetUserGrants**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResourceAccess.md#accesssetusergrants) | **PUT** /access/user/{user_id}/grants/{kind} | Set a user\&#39;s direct grants for one kind
*Role* | [**rolesAssignRoleToGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesassignroletogroup) | **POST** /roles/{role_id}/groups/{group_id} | Assign a role to a group
*Role* | [**rolesAssignRoleToUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesassignroletouser) | **POST** /roles/{role_id}/users/{user_id} | Assign a role to a user
*Role* | [**rolesCreateRole**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolescreaterole) | **POST** /roles/ | Create a custom role
*Role* | [**rolesDeleteRole**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesdeleterole) | **DELETE** /roles/{role_id} | Delete a role
*Role* | [**rolesReassignRoleHolders**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesreassignroleholders) | **POST** /roles/{role_id}/reassign | Move every holder of a role to another role
*Role* | [**rolesSetDefaultRole**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolessetdefaultrole) | **PUT** /roles/{role_id}/default | Set a role as the tenant default
*Role* | [**rolesUnassignRoleFromGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesunassignrolefromgroup) | **DELETE** /roles/{role_id}/groups/{group_id} | Unassign a role from a group
*Role* | [**rolesUnassignRoleFromUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesunassignrolefromuser) | **DELETE** /roles/{role_id}/users/{user_id} | Unassign a role from a user
*Role* | [**rolesUpdateRole**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md#rolesupdaterole) | **PATCH** /roles/{role_id} | Update a role
*Routines* | [**v1ActivateRoutine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1activateroutine) | **POST** /v1/routines | Activate a .routine.yaml, or a .routine.md onto a named agent
*Routines* | [**v1ArmTrigger**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1armtrigger) | **PUT** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Arm a trigger
*Routines* | [**v1DecideApproval**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1decideapproval) | **POST** /v1/routines/approvals/{approval_id}/decision | Approve or reject an ask
*Routines* | [**v1DisarmTrigger**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1disarmtrigger) | **DELETE** /v1/routines/{routine_id}/triggers/{trigger_id}/arm | Disarm a trigger
*Routines* | [**v1NamedAgents**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1namedagents) | **GET** /v1/routines/agents | The caller\&#39;s named agents, which a playbook is activated onto
*Routines* | [**v1PauseRoutine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1pauseroutine) | **POST** /v1/routines/{routine_id}/pause | Hold a Routine
*Routines* | [**v1PublishVersion**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1publishversion) | **POST** /v1/routines/{routine_id}/versions | Publish a new version and make it live
*Routines* | [**v1ResumeRoutine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1resumeroutine) | **POST** /v1/routines/{routine_id}/resume | Resume a held Routine
*Routines* | [**v1RetireRoutine**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1retireroutine) | **DELETE** /v1/routines/{routine_id} | Retire a Routine
*Routines* | [**v1StartRun**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1startrun) | **POST** /v1/routines/{routine_id}/triggers/{trigger_id}/runs | Run a Routine now
*Routines* | [**v1StopRun**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Routines.md#v1stoprun) | **POST** /v1/routines/{routine_id}/runs/{run_id}/stop | Stop an open run
*SandboxNetwork* | [**sandboxnetworkReadSandboxNetworkRules**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SandboxNetwork.md#sandboxnetworkreadsandboxnetworkrules) | **GET** /sandbox-network/rules | The sandbox network rules of the tenant\&#39;s groups and people
*SandboxNetwork* | [**sandboxnetworkSetSandboxNetworkRule**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SandboxNetwork.md#sandboxnetworksetsandboxnetworkrule) | **PUT** /sandbox-network/rules | Set the sandbox network rule of a group or a person
*Settings* | [**settingsCurrent**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Settings.md#settingscurrent) | **GET** /settings/current | Get current tenant settings
*Settings* | [**settingsUpdateCurrentSettings**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Settings.md#settingsupdatecurrentsettings) | **PATCH** /settings/current | Update current tenant settings
*Settings* | [**settingsUpdateSettings**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Settings.md#settingsupdatesettings) | **PATCH** /settings/{settings_id} | Update settings by id
*Settings* | [**settingsWebSearchEngines**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Settings.md#settingswebsearchengines) | **GET** /settings/web-search-engines | List available web search engines
*Sharepoint* | [**integrationsGetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationsgetiteminfo) | **GET** /integrations/sharepoint/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*Sharepoint* | [**integrationsGetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationsgetuserinfo) | **GET** /integrations/sharepoint/me | Get current SharePoint user
*Sharepoint* | [**integrationsIsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationsisconnected) | **GET** /integrations/sharepoint/connected | Check SharePoint connection
*Sharepoint* | [**integrationsListAllSites**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationslistallsites) | **GET** /integrations/sharepoint/sites | List SharePoint sites
*Sharepoint* | [**integrationsListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationslistchildren) | **GET** /integrations/sharepoint/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*Sharepoint* | [**integrationsListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharepoint.md#integrationslistdrives) | **GET** /integrations/sharepoint/sites/{site_id}/drives | List drives in a site
*SharepointV1* | [**sharepointv1Capabilities**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1capabilities) | **GET** /integrations/sharepoint/v1/capabilities | Get data source capabilities
*SharepointV1* | [**sharepointv1GetItemInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1getiteminfo) | **GET** /integrations/sharepoint/v1/drives/{drive_id}/items/{drive_item_id} | Get a drive item
*SharepointV1* | [**sharepointv1GetUserInfo**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1getuserinfo) | **GET** /integrations/sharepoint/v1/me | Get connected user profile
*SharepointV1* | [**sharepointv1IsConnected**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1isconnected) | **GET** /integrations/sharepoint/v1/connected | Check connection status
*SharepointV1* | [**sharepointv1ListChildren**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1listchildren) | **GET** /integrations/sharepoint/v1/drives/{drive_id}/items/{drive_item_id}/children | List children of a drive item
*SharepointV1* | [**sharepointv1ListDrives**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1listdrives) | **GET** /integrations/sharepoint/v1/sites/{site_id}/drives | List drives in a site
*SharepointV1* | [**sharepointv1ListRoots**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointV1.md#sharepointv1listroots) | **GET** /integrations/sharepoint/v1/roots | List top-level browse entries
*Sharing* | [**v1ListGrants**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharing.md#v1listgrants) | **GET** /v1/share/{object_type}/{object_id}/grants | List an object\&#39;s grants
*Sharing* | [**v1ShareObject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharing.md#v1shareobject) | **PUT** /v1/share/{object_type}/{object_id}/grants | Share an object
*Sharing* | [**v1ShareableTypes**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharing.md#v1shareabletypes) | **GET** /v1/share/types | The types that can be shared
*Sharing* | [**v1UnshareObject**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Sharing.md#v1unshareobject) | **DELETE** /v1/share/{object_type}/{object_id}/grants | Stop sharing an object
*Spaces* | [**v1ArchiveSelectedSpaceFiles**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1archiveselectedspacefiles) | **POST** /v1/spaces/{space_id}/files/archive-selection | Download an archive of selected workspace paths
*Spaces* | [**v1ArchiveSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1archivespacefile) | **GET** /v1/spaces/{space_id}/files/archive | Download a workspace folder as a zip
*Spaces* | [**v1ConvertSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1convertspacefile) | **POST** /v1/spaces/{space_id}/files/convert | Render a workspace page or Markdown file to PDF
*Spaces* | [**v1CreateSpaceFileComment**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1createspacefilecomment) | **POST** /v1/spaces/{space_id}/file-comments | Start a comment thread on a passage, or reply to one
*Spaces* | [**v1DeleteSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1deletespacefile) | **DELETE** /v1/spaces/{space_id}/files | Delete a workspace file
*Spaces* | [**v1DeleteSpaceFileComment**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1deletespacefilecomment) | **DELETE** /v1/spaces/{space_id}/file-comments/{comment_id} | Delete a comment you wrote
*Spaces* | [**v1DownloadSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1downloadspacefile) | **GET** /v1/spaces/{space_id}/files/raw | Download a workspace file
*Spaces* | [**v1EditSpaceFileComment**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1editspacefilecomment) | **PATCH** /v1/spaces/{space_id}/file-comments/{comment_id} | Rewrite a comment you wrote, or resolve or reopen a thread by its root
*Spaces* | [**v1ListSpaceFileComments**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1listspacefilecomments) | **GET** /v1/spaces/{space_id}/file-comments | List a file\&#39;s comment threads
*Spaces* | [**v1ListSpaceFileVersions**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1listspacefileversions) | **GET** /v1/spaces/{space_id}/files/history | List the versions kept of a workspace file
*Spaces* | [**v1ListSpaceFiles**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1listspacefiles) | **GET** /v1/spaces/{space_id}/files | List a space\&#39;s workspace files
*Spaces* | [**v1MoveSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1movespacefile) | **POST** /v1/spaces/{space_id}/files/move | Move or rename a workspace file
*Spaces* | [**v1PreviewSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1previewspacefile) | **GET** /v1/spaces/{space_id}/files/preview | Preview a workspace file
*Spaces* | [**v1RestoreSpaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1restorespacefile) | **POST** /v1/spaces/{space_id}/files/restore | Restore a version of a workspace file
*Spaces* | [**v1UploadWorkspaceFile**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Spaces.md#v1uploadworkspacefile) | **POST** /v1/spaces/{space_id}/attachments | Upload a file into the workspace
*Tag* | [**tagsDeleteTag**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tag.md#tagsdeletetag) | **DELETE** /tags/{tag_id} | Delete a tag
*Tag* | [**tagsNewTag**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tag.md#tagsnewtag) | **POST** /tags/ | Create a tag
*Tag* | [**tagsUpdateTag**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tag.md#tagsupdatetag) | **PATCH** /tags/{tag_id} | Rename a tag
*Tarif* | [**tarifsCreateTarif**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tarif.md#tarifscreatetarif) | **POST** /tarifs/ | Create a tarif plan
*Tarif* | [**tarifsDeleteTarif**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tarif.md#tarifsdeletetarif) | **DELETE** /tarifs/{tarif_id} | Delete a tarif plan
*Tarif* | [**tarifsUpdateTarif**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tarif.md#tarifsupdatetarif) | **PATCH** /tarifs/{tarif_id} | Update a tarif plan
*Template* | [**templatesCreate**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Template.md#templatescreate) | **POST** /templates/ | Create an email template
*Template* | [**templatesDelete**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Template.md#templatesdelete) | **DELETE** /templates/{template_id} | Delete an email template
*Template* | [**templatesGetEmailCatalog**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Template.md#templatesgetemailcatalog) | **GET** /templates/email-catalog | List customizable emails and their variables
*Template* | [**templatesSendTest**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Template.md#templatessendtest) | **POST** /templates/{template_id}/test-send | Send a test email of a template
*Template* | [**templatesUpdate**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Template.md#templatesupdate) | **PATCH** /templates/{template_id} | Update an email template
*Tenant* | [**tenantsAddLibraryToTenants**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsaddlibrarytotenants) | **POST** /tenants/{tenant_id}/libraries/{library_id} | Assign a library to a tenant
*Tenant* | [**tenantsCreateScimConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatescimconnection) | **POST** /tenants/{tenant_id}/scim-connections | Add a SCIM connection to a tenant
*Tenant* | [**tenantsCreateScimToken**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatescimtoken) | **POST** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens | Issue a SCIM bearer token
*Tenant* | [**tenantsCreateSsoConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatessoconnection) | **POST** /tenants/{tenant_id}/sso-connections | Add an SSO connection to a tenant
*Tenant* | [**tenantsCreateTenant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatetenant) | **POST** /tenants/ | Create a tenant
*Tenant* | [**tenantsCreateTenantConnector**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatetenantconnector) | **POST** /tenants/{tenant_id}/connectors/{connector_id} | Enable a connector for a tenant
*Tenant* | [**tenantsCreateTenantModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatetenantmodel) | **POST** /tenants/{tenant_id}/models | Add a custom model
*Tenant* | [**tenantsCreateTenantTool**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantscreatetenanttool) | **POST** /tenants/{tenant_id}/tools/{tool_id} | Enable a tool for a tenant
*Tenant* | [**tenantsDeleteScimConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletescimconnection) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id} | Delete a SCIM connection
*Tenant* | [**tenantsDeleteSsoConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletessoconnection) | **DELETE** /tenants/{tenant_id}/sso-connections/{connection_id} | Delete an SSO connection
*Tenant* | [**tenantsDeleteTenant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletetenant) | **DELETE** /tenants/{tenant_id} | Delete a tenant
*Tenant* | [**tenantsDeleteTenantConnector**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletetenantconnector) | **DELETE** /tenants/{tenant_id}/connectors/{connector_id} | Disable a connector for a tenant
*Tenant* | [**tenantsDeleteTenantModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletetenantmodel) | **DELETE** /tenants/{tenant_id}/models/{model_id} | Disable a model for a tenant
*Tenant* | [**tenantsDeleteTenantTool**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsdeletetenanttool) | **DELETE** /tenants/{tenant_id}/tools/{tool_id} | Disable a tool for a tenant
*Tenant* | [**tenantsGetCurrentTenant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsgetcurrenttenant) | **GET** /tenants/current | Get current tenant
*Tenant* | [**tenantsGetScimConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsgetscimconnection) | **GET** /tenants/{tenant_id}/scim-connections/{connection_id} | Get a SCIM connection
*Tenant* | [**tenantsGetSsoConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsgetssoconnection) | **GET** /tenants/{tenant_id}/sso-connections/{connection_id} | Get an SSO connection
*Tenant* | [**tenantsGetTenantModelConfig**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsgettenantmodelconfig) | **GET** /tenants/{tenant_id}/models/{model_id}/config | Get a custom model\&#39;s configuration
*Tenant* | [**tenantsListScimConnections**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantslistscimconnections) | **GET** /tenants/{tenant_id}/scim-connections | List a tenant\&#39;s SCIM connections
*Tenant* | [**tenantsListSsoConnections**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantslistssoconnections) | **GET** /tenants/{tenant_id}/sso-connections | List a tenant\&#39;s SSO connections
*Tenant* | [**tenantsListTenantModels**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantslisttenantmodels) | **GET** /tenants/{tenant_id}/models | List the tenant\&#39;s models
*Tenant* | [**tenantsPutTenantModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsputtenantmodel) | **PUT** /tenants/{tenant_id}/models/{model_id} | Enable a model for a tenant
*Tenant* | [**tenantsRemoveTenantLibraryMember**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsremovetenantlibrarymember) | **DELETE** /tenants/{tenant_id}/libraries/{library_id} | Unassign a library from a tenant
*Tenant* | [**tenantsRemoveTenantTarif**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsremovetenanttarif) | **DELETE** /tenants/{tenant_id}/tarif | Remove a tenant\&#39;s tariff
*Tenant* | [**tenantsRevokeScimToken**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsrevokescimtoken) | **DELETE** /tenants/{tenant_id}/scim-connections/{connection_id}/tokens/{token_id} | Revoke a SCIM bearer token
*Tenant* | [**tenantsStartSsoConnectionTest**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsstartssoconnectiontest) | **POST** /tenants/{tenant_id}/sso-connections/{connection_id}/test | Start a test login through an SSO connection
*Tenant* | [**tenantsTestTenantModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantstesttenantmodel) | **POST** /tenants/{tenant_id}/models/test | Test a custom model\&#39;s connection
*Tenant* | [**tenantsUpdateCurrentTenant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsupdatecurrenttenant) | **PATCH** /tenants/current | Update current tenant
*Tenant* | [**tenantsUpdateScimConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsupdatescimconnection) | **PATCH** /tenants/{tenant_id}/scim-connections/{connection_id} | Update a SCIM connection
*Tenant* | [**tenantsUpdateSsoConnection**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsupdatessoconnection) | **PATCH** /tenants/{tenant_id}/sso-connections/{connection_id} | Update an SSO connection
*Tenant* | [**tenantsUpdateTenant**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsupdatetenant) | **PATCH** /tenants/{tenant_id} | Update a tenant
*Tenant* | [**tenantsUpdateTenantModel**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsupdatetenantmodel) | **PATCH** /tenants/{tenant_id}/models/{model_id} | Edit a custom model
*Tenant* | [**tenantsVerifyCurrentTenantDomain**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tenant.md#tenantsverifycurrenttenantdomain) | **POST** /tenants/current/domains/{domain}/verify | Verify a domain of the current tenant via DNS
*TenantPluginApprovals* | [**tenantsDeletePluginApproval**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantPluginApprovals.md#tenantsdeletepluginapproval) | **DELETE** /tenants/{tenant_id}/plugins/{tool_id}/approval | Remove a tenant\&#39;s approval for a plugin (nnext\&#39;s own rule applies)
*TenantPluginApprovals* | [**tenantsListPluginApprovals**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantPluginApprovals.md#tenantslistpluginapprovals) | **GET** /tenants/{tenant_id}/plugins/approvals | List a tenant\&#39;s plugin approvals
*TenantPluginApprovals* | [**tenantsSetPluginApproval**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantPluginApprovals.md#tenantssetpluginapproval) | **PUT** /tenants/{tenant_id}/plugins/{tool_id}/approval | Set a tenant\&#39;s approval for a plugin
*Transcription* | [**transcriptionsCreateTranscription**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Transcription.md#transcriptionscreatetranscription) | **POST** /transcriptions/ | Transcribe an audio file
*Usage* | [**llmMyAgentsUsage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmyagentsusage) | **GET** /llm/usage/me/agents | Get the agents I used
*Usage* | [**llmMyDailyUsage**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmydailyusage) | **GET** /llm/usage/me/daily | Get my tokens per day
*Usage* | [**llmMyData**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmydata) | **GET** /llm/usage/me/data | Count the chats and files the HUB stores for me
*Usage* | [**llmMyUsageBreakdown**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmyusagebreakdown) | **GET** /llm/usage/me/breakdown | Get my usage by model and by HUB app
*Usage* | [**llmMyUsageMonths**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmyusagemonths) | **GET** /llm/usage/me/months | List the months I have usage in
*Usage* | [**llmMyUsageSummary**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Usage.md#llmmyusagesummary) | **GET** /llm/usage/me/summary | Get my monthly cost, budget and activity
*User* | [**usersActivateUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersactivateuser) | **POST** /users/{user_id}/activate | Activate a user
*User* | [**usersCreateGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#userscreategroup) | **POST** /users/groups | Create a user group
*User* | [**usersCreateUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#userscreateuser) | **POST** /users/ | Create a user
*User* | [**usersDeactivateUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersdeactivateuser) | **POST** /users/{user_id}/deactivate | Deactivate a user
*User* | [**usersDeleteGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersdeletegroup) | **DELETE** /users/groups/{group_id} | Delete a user group
*User* | [**usersDeleteUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersdeleteuser) | **DELETE** /users/{user_id} | Delete a user
*User* | [**usersGetMyself**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersgetmyself) | **GET** /users/me | Get current user
*User* | [**usersResetSsoIdentityRoute**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersresetssoidentityroute) | **POST** /users/{user_id}/reset-sso-identity | Reset a user\&#39;s sign-in identity so the next SSO login links by email
*User* | [**usersSyncExternalGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#userssyncexternalgroup) | **POST** /users/groups/{group_id}/sync | Sync an external group\&#39;s members
*User* | [**usersUpdateGroup**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersupdategroup) | **PATCH** /users/groups/{group_id} | Update a user group
*User* | [**usersUpdateUser**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersupdateuser) | **PATCH** /users/{user_id} | Update a user
*User* | [**usersUpsertMembers**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/User.md#usersupsertmembers) | **PUT** /users/members/{group_id} | Set user group members
*WellKnown* | [**wellKnownJwks**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WellKnown.md#wellknownjwks) | **GET** /.well-known/jwks.json | JSON Web Key Set
*Workflow* | [**workflowsCancelWorkflowRun**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowscancelworkflowrun) | **POST** /workflows/{workflow_id}/runs/{run_id}/cancel | Cancel Workflow Run
*Workflow* | [**workflowsCreateRun**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowscreaterun) | **POST** /workflows/{workflow_id}/runs | Create Run
*Workflow* | [**workflowsCreateRunStreamToken**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowscreaterunstreamtoken) | **POST** /workflows/{workflow_id}/runs/{run_id}/stream-token | Create Run Stream Token
*Workflow* | [**workflowsCreateWorkflow**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowscreateworkflow) | **POST** /workflows/ | Create Workflow
*Workflow* | [**workflowsDeleteWorkflow**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowsdeleteworkflow) | **DELETE** /workflows/{workflow_id} | Delete Workflow
*Workflow* | [**workflowsRefineWorkflow**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowsrefineworkflow) | **POST** /workflows/{workflow_id}/chat | Refine Workflow
*Workflow* | [**workflowsStreamRunEvents**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowsstreamrunevents) | **POST** /workflows/{workflow_id}/runs/{run_id}/events | Stream Run Events
*Workflow* | [**workflowsUpdateWorkflow**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md#workflowsupdateworkflow) | **PATCH** /workflows/{workflow_id} | Update Workflow
*WorkflowRead* | [**v1GetWorkflow**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowRead.md#v1getworkflow) | **GET** /v1/read/workflows/{public_id} | One workflow, if readable
*WorkflowRead* | [**v1GetWorkflowRun**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowRead.md#v1getworkflowrun) | **GET** /v1/read/workflow-runs/{public_id} | One run with its node stats
*WorkflowRead* | [**v1ListWorkflowRuns**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowRead.md#v1listworkflowruns) | **GET** /v1/read/workflow-runs | Run history of one workflow
*WorkflowRead* | [**v1ListWorkflows**](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowRead.md#v1listworkflows) | **GET** /v1/read/workflows | List the workflows the caller may read


### Documentation For Models

 - [AccessItemOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AccessItemOut.md)
 - [AccessKind](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AccessKind.md)
 - [ActivateBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ActivateBody.md)
 - [AgentUsage](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentUsage.md)
 - [AgentUsageMetrics](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentUsageMetrics.md)
 - [AgentUsageResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentUsageResponse.md)
 - [AgentUsageRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentUsageRow.md)
 - [AgentsUsageResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AgentsUsageResponse.md)
 - [ApiKeyCreateRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyCreateRequest.md)
 - [ApiKeyCreateResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyCreateResponse.md)
 - [ApiKeyInventoryRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyInventoryRequest.md)
 - [ApiKeyInventoryResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyInventoryResponse.md)
 - [ApiKeyInventoryRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyInventoryRow.md)
 - [ApiKeyObject](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApiKeyObject.md)
 - [AppShare](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AppShare.md)
 - [Application](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Application.md)
 - [ApplicationAccessIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationAccessIn.md)
 - [ApplicationGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationGroupOut.md)
 - [ApplicationMemberOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ApplicationMemberOut.md)
 - [ArchiveSelectionBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ArchiveSelectionBody.md)
 - [Assistant](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Assistant.md)
 - [AssistantCatalogModelOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantCatalogModelOut.md)
 - [AssistantCatalogToolOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantCatalogToolOut.md)
 - [AssistantDuplicateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantDuplicateIn.md)
 - [AssistantDuplicateOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantDuplicateOut.md)
 - [AssistantDuplicateSkipped](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantDuplicateSkipped.md)
 - [AssistantGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantGroupOut.md)
 - [AssistantGroupsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantGroupsIn.md)
 - [AssistantId](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantId.md)
 - [AssistantIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantIn.md)
 - [AssistantInputTypeEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantInputTypeEnum.md)
 - [AssistantLibrary](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantLibrary.md)
 - [AssistantMemberGrantedViaEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMemberGrantedViaEnum.md)
 - [AssistantMemberOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMemberOut.md)
 - [AssistantMembersIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantMembersIn.md)
 - [AssistantSort](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantSort.md)
 - [AssistantTierEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantTierEnum.md)
 - [AssistantTool](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantTool.md)
 - [AssistantUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantUpdate.md)
 - [AssistantVersionOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantVersionOut.md)
 - [AssistantVisibilityEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantVisibilityEnum.md)
 - [AssistantVisibilityUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AssistantVisibilityUpdate.md)
 - [AttachmentRefIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AttachmentRefIn.md)
 - [AvatarColor](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/AvatarColor.md)
 - [BudgetAlert](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetAlert.md)
 - [BudgetAlertRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetAlertRequest.md)
 - [BudgetAlertUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetAlertUpdate.md)
 - [BudgetForecast](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetForecast.md)
 - [BudgetSummary](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetSummary.md)
 - [BudgetTopUpOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetTopUpOut.md)
 - [BudgetTopUpRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BudgetTopUpRequest.md)
 - [BulkDeleteOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BulkDeleteOut.md)
 - [BulkDeleteRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BulkDeleteRequest.md)
 - [BulkResult](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BulkResult.md)
 - [BusiestDay](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/BusiestDay.md)
 - [CallOutput](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CallOutput.md)
 - [CategoryOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CategoryOut.md)
 - [Channel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Channel.md)
 - [Chat](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Chat.md)
 - [ChatConsultIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatConsultIn.md)
 - [ChatExportFormat](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatExportFormat.md)
 - [ChatGroup](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatGroup.md)
 - [ChatGroupColor](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatGroupColor.md)
 - [ChatGroupIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatGroupIn.md)
 - [ChatGroupUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatGroupUpdateIn.md)
 - [ChatIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatIn.md)
 - [ChatInactiveDocumentOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatInactiveDocumentOut.md)
 - [ChatLibrary](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatLibrary.md)
 - [ChatModelIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatModelIn.md)
 - [ChatMoveIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChatMoveIn.md)
 - [ChunkOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChunkOut.md)
 - [ChunkSearchRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChunkSearchRequest.md)
 - [ChunkSearchResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ChunkSearchResponse.md)
 - [ClarificationAnswer](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ClarificationAnswer.md)
 - [CollectionRefOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CollectionRefOut.md)
 - [CompanyTemplateOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplateOut.md)
 - [CompanyTemplateType](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CompanyTemplateType.md)
 - [ConnectorAuthType](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ConnectorAuthType.md)
 - [ConnectorStatusOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ConnectorStatusOut.md)
 - [ConvertBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ConvertBody.md)
 - [CopySkipReason](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CopySkipReason.md)
 - [CostByModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostByModel.md)
 - [CostBySource](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostBySource.md)
 - [CostCachedTokens](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostCachedTokens.md)
 - [CostCompletionTokens](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostCompletionTokens.md)
 - [CostPromptTokens](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostPromptTokens.md)
 - [CostTimeseriesPoint](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CostTimeseriesPoint.md)
 - [CredentialIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CredentialIn.md)
 - [CredentialPartOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CredentialPartOut.md)
 - [CredentialTemplateOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CredentialTemplateOut.md)
 - [CustomConnectorCreate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnectorCreate.md)
 - [CustomConnectorOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnectorOut.md)
 - [CustomConnectorUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomConnectorUpdate.md)
 - [CustomModelConfigOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomModelConfigOut.md)
 - [CustomModelIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomModelIn.md)
 - [CustomModelTestIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomModelTestIn.md)
 - [CustomModelUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/CustomModelUpdate.md)
 - [DailyUsage](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DailyUsage.md)
 - [DailyUsageResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DailyUsageResponse.md)
 - [DataSourceCapabilities](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceCapabilities.md)
 - [DataSourceDriveModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceDriveModel.md)
 - [DataSourceFolderModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceFolderModel.md)
 - [DataSourceItemModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceItemModel.md)
 - [DataSourceSiteModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceSiteModel.md)
 - [DataSourceUserModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DataSourceUserModel.md)
 - [DateWindowRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DateWindowRequest.md)
 - [DecisionBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DecisionBody.md)
 - [DetectIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DetectIn.md)
 - [DetectOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DetectOut.md)
 - [DeviceAuthorizationOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DeviceAuthorizationOut.md)
 - [DeviceTokenOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DeviceTokenOut.md)
 - [DirAgent](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DirAgent.md)
 - [DirectFileUrl](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DirectFileUrl.md)
 - [Document](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Document.md)
 - [DocumentCopied](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentCopied.md)
 - [DocumentCopyIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentCopyIn.md)
 - [DocumentCopyOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentCopyOut.md)
 - [DocumentCopySkipped](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentCopySkipped.md)
 - [DocumentMetrics](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentMetrics.md)
 - [DocumentTextOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentTextOut.md)
 - [DocumentUsageRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentUsageRequest.md)
 - [DocumentUsageResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentUsageResponse.md)
 - [DocumentUsageRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/DocumentUsageRow.md)
 - [EmailCatalogOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EmailCatalogOut.md)
 - [EmailDelayIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EmailDelayIn.md)
 - [EmailDelayOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EmailDelayOut.md)
 - [EmailSpec](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EmailSpec.md)
 - [EmailTemplateKey](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EmailTemplateKey.md)
 - [EntitiesValue](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EntitiesValue.md)
 - [EntraDirectoryStatusOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EntraDirectoryStatusOut.md)
 - [EntraGroupConnectionOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EntraGroupConnectionOut.md)
 - [EntraGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EntraGroupOut.md)
 - [EntraGroupSearchOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/EntraGroupSearchOut.md)
 - [Example](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Example.md)
 - [FeatureFlagOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FeatureFlagOut.md)
 - [FeatureFlagSetIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FeatureFlagSetIn.md)
 - [FolderIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FolderIn.md)
 - [FolderUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FolderUpdateIn.md)
 - [FormField](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FormField.md)
 - [FormFieldTypeEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/FormFieldTypeEnum.md)
 - [GrantBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GrantBody.md)
 - [GrantIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GrantIn.md)
 - [GrantOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GrantOut.md)
 - [GranteeCandidate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GranteeCandidate.md)
 - [GroupAppAccessIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GroupAppAccessIn.md)
 - [GroupIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GroupIn.md)
 - [GroupSyncOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/GroupSyncOut.md)
 - [HTTPValidationError](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/HTTPValidationError.md)
 - [Hosting](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Hosting.md)
 - [IdleAssistant](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/IdleAssistant.md)
 - [InvitationIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/InvitationIn.md)
 - [InvitationOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/InvitationOut.md)
 - [ItemType](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ItemType.md)
 - [LLMConnectionTestOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LLMConnectionTestOut.md)
 - [Library](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Library.md)
 - [LibraryFolder](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryFolder.md)
 - [LibraryGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryGroupOut.md)
 - [LibraryGroupsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryGroupsIn.md)
 - [LibraryIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryIn.md)
 - [LibraryMemberBulkDelete](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryMemberBulkDelete.md)
 - [LibraryMemberBulkIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryMemberBulkIn.md)
 - [LibraryMemberIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryMemberIn.md)
 - [LibraryMemberOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryMemberOut.md)
 - [LibrarySort](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibrarySort.md)
 - [LibraryUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LibraryUpdateIn.md)
 - [LicenseUtilization](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LicenseUtilization.md)
 - [LocationInner](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/LocationInner.md)
 - [MemberOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MemberOut.md)
 - [MessageDetailOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageDetailOut.md)
 - [MessageFileOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageFileOut.md)
 - [MessageIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageIn.md)
 - [MessageSubmitOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageSubmitOut.md)
 - [MessageTokensResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageTokensResponse.md)
 - [MessageTurnOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MessageTurnOut.md)
 - [ModelDelta](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelDelta.md)
 - [ModelList](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelList.md)
 - [ModelObject](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelObject.md)
 - [ModelShare](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelShare.md)
 - [ModelSourceEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelSourceEnum.md)
 - [ModelTierEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ModelTierEnum.md)
 - [MoveBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MoveBody.md)
 - [MoversResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MoversResponse.md)
 - [MyAssistantMembershipOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MyAssistantMembershipOut.md)
 - [MyDataOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/MyDataOut.md)
 - [NeulandAssistantsTaggingOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/NeulandAssistantsTaggingOut.md)
 - [NeulandMarketplaceAssistantSchemasTaggingOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/NeulandMarketplaceAssistantSchemasTaggingOut.md)
 - [OAuth2ProviderEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OAuth2ProviderEnum.md)
 - [OpenFileIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OpenFileIn.md)
 - [OutputFormat](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/OutputFormat.md)
 - [Ownership](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Ownership.md)
 - [PlanStatus](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PlanStatus.md)
 - [PluginApprovalIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PluginApprovalIn.md)
 - [PluginApprovalOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PluginApprovalOut.md)
 - [Project](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Project.md)
 - [ProjectGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectGroupOut.md)
 - [ProjectGroupsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectGroupsIn.md)
 - [ProjectId](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectId.md)
 - [ProjectIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectIn.md)
 - [ProjectLibrary](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectLibrary.md)
 - [ProjectMemberBulkDelete](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectMemberBulkDelete.md)
 - [ProjectMemberBulkIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectMemberBulkIn.md)
 - [ProjectMemberIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectMemberIn.md)
 - [ProjectMemberOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectMemberOut.md)
 - [ProjectSort](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectSort.md)
 - [ProjectUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ProjectUpdate.md)
 - [Prompt](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Prompt.md)
 - [PromptFolder](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptFolder.md)
 - [PromptGroupOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptGroupOut.md)
 - [PromptGroupsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptGroupsIn.md)
 - [PromptIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptIn.md)
 - [PromptOptimizeIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptOptimizeIn.md)
 - [PromptOptimizeOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PromptOptimizeOut.md)
 - [PublishBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/PublishBody.md)
 - [RateableTypeEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RateableTypeEnum.md)
 - [Rating](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Rating.md)
 - [RatingIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RatingIn.md)
 - [ReasoningEffortEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ReasoningEffortEnum.md)
 - [ReasoningEffortOrAutoEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ReasoningEffortOrAutoEnum.md)
 - [RegionAnnotationIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RegionAnnotationIn.md)
 - [RenameBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RenameBody.md)
 - [RephraseStyleEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RephraseStyleEnum.md)
 - [ResetSsoIdentityOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResetSsoIdentityOut.md)
 - [ResponseAuthGetEntraGroupsValue](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseAuthGetEntraGroupsValue.md)
 - [ResponseDropboxListRoots](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseDropboxListRoots.md)
 - [ResponseGoogledriveListRoots](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseGoogledriveListRoots.md)
 - [ResponseNextcloudListRoots](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseNextcloudListRoots.md)
 - [ResponseOnedriveListRoots](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseOnedriveListRoots.md)
 - [ResponseSharepointv1ListRoots](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResponseSharepointv1ListRoots.md)
 - [RestoreBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RestoreBody.md)
 - [ResumeIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ResumeIn.md)
 - [Role](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Role.md)
 - [RoleIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RoleIn.md)
 - [RoleReassignIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RoleReassignIn.md)
 - [RoleReassignOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RoleReassignOut.md)
 - [RoleUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RoleUpdateIn.md)
 - [RunCancelOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RunCancelOut.md)
 - [RunCreateOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/RunCreateOut.md)
 - [SandboxNetworkRuleIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SandboxNetworkRuleIn.md)
 - [SandboxNetworkRuleOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SandboxNetworkRuleOut.md)
 - [SandboxNetworkRuleRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SandboxNetworkRuleRow.md)
 - [ScimConnectionIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimConnectionIn.md)
 - [ScimConnectionOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimConnectionOut.md)
 - [ScimConnectionUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimConnectionUpdateIn.md)
 - [ScimTokenCreatedOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimTokenCreatedOut.md)
 - [ScimTokenIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimTokenIn.md)
 - [ScimTokenOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ScimTokenOut.md)
 - [Settings](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Settings.md)
 - [SettingsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SettingsIn.md)
 - [ShareableTypeOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ShareableTypeOut.md)
 - [SharedAnswerIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharedAnswerIn.md)
 - [SharepointDriveModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointDriveModel.md)
 - [SharepointFolderModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointFolderModel.md)
 - [SharepointItemModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointItemModel.md)
 - [SharepointSiteModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointSiteModel.md)
 - [SharepointUserModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SharepointUserModel.md)
 - [SpacesKeyBudgetUsd](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SpacesKeyBudgetUsd.md)
 - [SpacesKeyBudgetUsd1](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SpacesKeyBudgetUsd1.md)
 - [SsoConnectionDeletedOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoConnectionDeletedOut.md)
 - [SsoConnectionIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoConnectionIn.md)
 - [SsoConnectionOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoConnectionOut.md)
 - [SsoConnectionUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoConnectionUpdateIn.md)
 - [SsoInitOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoInitOut.md)
 - [SsoLinkedDomainOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SsoLinkedDomainOut.md)
 - [StartBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/StartBody.md)
 - [StreamTokenOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/StreamTokenOut.md)
 - [SubjectRef](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SubjectRef.md)
 - [SubtenantUsageResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SubtenantUsageResponse.md)
 - [SubtenantUsageRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/SubtenantUsageRow.md)
 - [Tag](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tag.md)
 - [TagIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TagIn.md)
 - [TaggableTypeEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TaggableTypeEnum.md)
 - [Tagging](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tagging.md)
 - [Tarif](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tarif.md)
 - [TarifIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TarifIn.md)
 - [TarifStatusEnum](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TarifStatusEnum.md)
 - [TemplateChatOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TemplateChatOut.md)
 - [TemplateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TemplateIn.md)
 - [TemplateNotesOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TemplateNotesOut.md)
 - [TemplateOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TemplateOut.md)
 - [TemplateUpdate](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TemplateUpdate.md)
 - [TenantCell](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantCell.md)
 - [TenantCellOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantCellOut.md)
 - [TenantCellsIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantCellsIn.md)
 - [TenantDomainOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantDomainOut.md)
 - [TenantIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantIn.md)
 - [TenantLLM](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantLLM.md)
 - [TenantModelIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantModelIn.md)
 - [TenantModelOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantModelOut.md)
 - [TenantOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantOut.md)
 - [TenantUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TenantUpdateIn.md)
 - [TestSendIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TestSendIn.md)
 - [TestSendOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TestSendOut.md)
 - [Tier](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Tier.md)
 - [TimeseriesPoint](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TimeseriesPoint.md)
 - [TimeseriesResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TimeseriesResponse.md)
 - [TokenTimeseriesPerModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TokenTimeseriesPerModel.md)
 - [TokenTimeseriesPoint](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TokenTimeseriesPoint.md)
 - [TokensPerModel](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TokensPerModel.md)
 - [TokensTimeseriesResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TokensTimeseriesResponse.md)
 - [ToolCallOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ToolCallOut.md)
 - [ToolCallProgressStepOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ToolCallProgressStepOut.md)
 - [Topic](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Topic.md)
 - [TranscriptionOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TranscriptionOut.md)
 - [TranscriptionSegment](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/TranscriptionSegment.md)
 - [Translation](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Translation.md)
 - [UploadCompleteData](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadCompleteData.md)
 - [UploadCompleteOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadCompleteOut.md)
 - [UploadFileSpec](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadFileSpec.md)
 - [UploadSkippedOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadSkippedOut.md)
 - [UploadTargetOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadTargetOut.md)
 - [UploadTargetsData](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadTargetsData.md)
 - [UploadTargetsOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UploadTargetsOut.md)
 - [UsageBreakdown](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageBreakdown.md)
 - [UsageCostRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageCostRequest.md)
 - [UsageCostResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageCostResponse.md)
 - [UsageEntity](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageEntity.md)
 - [UsageMetrics](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageMetrics.md)
 - [UsageMonths](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageMonths.md)
 - [UsageQueryRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageQueryRequest.md)
 - [UsageQueryResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageQueryResponse.md)
 - [UsageRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageRequest.md)
 - [UsageRow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageRow.md)
 - [UsageSummary](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UsageSummary.md)
 - [UserAccessOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserAccessOut.md)
 - [UserGrantIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserGrantIn.md)
 - [UserGrantOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserGrantOut.md)
 - [UserGroup](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserGroup.md)
 - [UserGroupMember](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserGroupMember.md)
 - [UserGroupSource](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserGroupSource.md)
 - [UserIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserIn.md)
 - [UserMeOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserMeOut.md)
 - [UserOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserOut.md)
 - [UserRoleOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserRoleOut.md)
 - [UserUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UserUpdateIn.md)
 - [UtilizationRequest](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UtilizationRequest.md)
 - [UtilizationResponse](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/UtilizationResponse.md)
 - [ValidationError](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/ValidationError.md)
 - [VariableSpec](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/VariableSpec.md)
 - [VersionBody](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/VersionBody.md)
 - [VersionModelOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/VersionModelOut.md)
 - [Workflow](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/Workflow.md)
 - [WorkflowChatIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowChatIn.md)
 - [WorkflowChatOut](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowChatOut.md)
 - [WorkflowIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowIn.md)
 - [WorkflowUpdateIn](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/nodejs/sdk/docs/WorkflowUpdateIn.md)


<a id="documentation-for-authorization"></a>
## Documentation For Authorization


Authentication schemes defined for the API:
<a id="OAuth2PasswordBearer"></a>
### OAuth2PasswordBearer

- **Type**: OAuth
- **Flow**: password
- **Authorization URL**: 
- **Scopes**: N/A

<a id="APIKeyHeader"></a>
### APIKeyHeader

- **Type**: API key
- **API key parameter name**: X-API-KEY
- **Location**: HTTP header

