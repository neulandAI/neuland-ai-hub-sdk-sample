# Changelog

Python (`neuland-hub-sdk`) and Node (`@neulandai/neuland-hub-sdk`) share one version.

## 2.0.1

No code change. The link to the documentation in the package READMEs pointed to
`docs.neuland-hub.ai`, where the SDK pages no longer are. It now points to
<https://legacy-docs.neuland-hub.ai>.

## 2.0.0

Generated from Hub `v4.0.0-rc.4`. A breaking release: 80 methods that 1.4.0 shipped are
removed, and a few signatures changed with the Hub. Read "Removed" and "Changed" before
upgrading from 1.4.0.

The SDK now has 381 methods (1.4.0: 305): 225 carried over from 1.4.0, 156 new.

### Added

160 methods, by area. The Node name is given; Python is the same in snake_case
(`v1ListChats` is `v1_list_chats`).

- **Read API (`/v1/read/...`)**, 29 methods in the new classes `ProjectRead`, `ChatRead`,
  `DocumentRead`, `LibraryRead`, `AssistantRead`, `PromptRead`, `AppRead`, `WorkflowRead`,
  `MemberRead`, `FavoriteRead` and `Reads`: list and fetch what the caller may read, for
  example `v1ListChats`, `v1ListMessages` (a chat transcript, incrementally),
  `v1ListDocuments`, `v1GetAssistant`, `v1AssistantVersions`, `v1ListWorkflowRuns`,
  `v1ListMembers`, `v1ListRoutines`.
- **Sharing** (class `Sharing`): `v1ShareObject`, `v1UnshareObject`, `v1ListGrants`,
  `v1ShareableTypes`.
- **Spaces workspace files** (class `Spaces`, 15 methods): upload, list, download, preview,
  move, delete, restore and convert files (`v1UploadWorkspaceFile`, `v1ListSpaceFiles`,
  `v1DownloadSpaceFile`, `v1ArchiveSpaceFile`, `v1ListSpaceFileVersions`, ...) and comment
  threads on a file (`v1CreateSpaceFileComment`, ...).
- **Artifacts** (class `Artifacts`, 13 methods): publish a workspace file
  (`v1PublishArtifact`), list (`v1ListArtifacts`, `v1ListMyArtifacts`,
  `v1ListSharedArtifacts`), read versions and content, rename, share
  (`v1GrantArtifactAccess`, `v1RevokeArtifactAccess`) and take down.
- **Routines** (class `Routines`, 11 methods): activate, publish a version, pause, resume,
  retire, arm and disarm triggers, start and stop runs, decide an approval.
- **Agents and agent hosts** (class `AgentAuthProtocol`, 13 methods): the caller's agents
  (`v1Mine`, `v1RevokeMine`), approval requests (`v1Waiting`, `v1Detail`, `v1Answer`), and
  agent hosts (`v1RegisterHost`, `v1ListHosts`, `v1Link`, `v1Unlink`, `v1RevokeHostById`).
- **Corpus retrieval** (class `Corpus`): `v1ListCollections`, `v1Search`.
- **Chats**: chat groups (`chatgroupsCreateChatGroup`, `chatgroupsUpdateChatGroup`,
  `chatgroupsDeleteChatGroup`, `chatgroupsAddChatToGroup`, `chatgroupsRemoveChatFromGroup`),
  `chatsMoveChat`, `chatsSetChatModel`, `chatsSetChatConsult`,
  `chatsExemptChatFromRetention`, `chatsUnexemptChatFromRetention`.
- **Documents**: `documentsDeleteDocuments` (bulk delete), `documentsCopyDocuments`, and
  direct uploads with `documentsMintUploadUrls` and `documentsCompleteUpload`.
- **Folders for libraries and prompts**: `libraryfoldersCreateFolder`, `...UpdateFolder`,
  `...DeleteFolder`, `...FileItem`, `...UnfileItem`, and the same five as `promptfolders...`.
- **Favourites** (class `Favorite`): `favoritesAddFavorite`, `favoritesRemoveFavorite`.
- **Company templates** (class `CompanyTemplate`): list, notes, preview, set up, remove.
- **Tenant administration**: custom models (`tenantsListTenantModels`,
  `tenantsCreateTenantModel`, `tenantsUpdateTenantModel`, `tenantsTestTenantModel`,
  `tenantsGetTenantModelConfig`), SSO connections (7 methods, `tenantsListSsoConnections`
  ...), SCIM connections and tokens (7 methods, `tenantsListScimConnections` ...),
  `tenantsVerifyCurrentTenantDomain`, sandbox network rules (class `SandboxNetwork`), tenant
  notification settings (class `Notification`), `usersResetSsoIdentityRoute`.
- **Own usage** (class `Usage`): `llmMyUsageSummary`, `llmMyDailyUsage`,
  `llmMyUsageBreakdown`, `llmMyAgentsUsage`, `llmMyUsageMonths`, `llmMyData`; and
  `llmUsageExport` (usage as CSV).
- Also: `assistantsDuplicateAssistant`, `assistantGetCatalogModel`,
  `authStartDeviceSignIn`, `messagesAnswerSharedQuestion`, `templatesSendTest`.

### Changed

- **`authLogin` / `auth_login`: arguments after `password` changed (Hub change).**
  `username` and `password` stay the first two arguments, so
  `authLogin(username, password)` works as before; both are now optional. What follows
  them is now `grantType`, `deviceCode`, `refreshToken`, `clientId`. The header arguments
  (`userAgent`, `xRealIp`, `xForwardedFor`, `xClientIp`), `sessionId`, `scope` and
  `clientSecret` are gone. **Node: a call that passed anything after `password`
  positionally, including the axios `options`, must be updated.** The result type is
  `DeviceTokenOut` (`TokenOut` plus optional `expires_in` and `refresh_token`).
- **Node: `assistantsSubmitAssistant` has a new `avatarColor` argument after `avatar`**, so
  `instructions` and every argument after it moves one place.
- **Node: `messagesSubmitMessage` has a new `libraryIds` argument after `libraryId`**, so
  `formData`, `formFields`, `playground` and `disabledToolNames` move one place. New at the
  end, before `options`: `pluginApprovals`, `autoMode`, `annotations`, `attachments`,
  `clientAttachment`, `openFiles`.
- **Node: `tenantsUpdateCurrentTenant` has a new `force` argument
  before `cookieName`.** A call that passes `cookieName` or `options` must add `undefined`
  for `force`.
- **Node: `transcriptionsCreateTranscription` has new `language`, `diarize` and `prompt`
  arguments before `options`.** A call that passes `options` must add three `undefined`.
- `assistantsUpdateAssistant` takes `AssistantUpdate` instead of `AssistantIn`, and
  `projectsUpdateProject` takes `ProjectUpdate` instead of `ProjectIn`. Python keyword
  callers rename `assistant_in=` to `assistant_update=` and `project_in=` to `project_update=`.
- `LibraryMemberIn` and `ProjectMemberIn` have a new required field `tier`.
- Result types (Python): `auth_get_entra_group` returns `EntraGroupOut` and
  `auth_search_entra_groups` returns `EntraGroupSearchOut` (both were `Dict[str, object]`),
  `chats_list_chat_message_turns` returns `List[MessageTurnOut]` (was `object`),
  `projects_add_members` returns `List[ProjectMemberOut]` (was `List[ProjectMember]`),
  `workflows_stream_run_events` returns `None` (was `object`).
- `documentsUploadDocuments` / `documents_upload_documents` now calls `POST /documents`
  (the Hub renamed `POST /documents/`). Name and arguments are unchanged.
- **Python: `documents_get_file` and `files_download_file` return `bytes`** (were `object`:
  a `str` for a text file, an error for any other file). Decode the bytes yourself when
  the file is text. Node: the declared type is now `File`; pass
  `{ responseType: "arraybuffer" }` as before.

### Fixed

Present in 1.4.0 as well, fixed here:

- **Several ids in a form field were sent as one comma-joined value**, which the Hub rejects
  (`422 uuid_parsing`) or reads as one id. Both SDKs now send one field per value:
  `documentIds` and `disabledToolNames` (and the new `libraryIds`) of
  `messagesSubmitMessage`, `documentIds` of `chatsDeactivateDocuments` and
  `chatsRemoveInactiveDocuments`, `driveItemIds` of `documentsImportDocuments` and
  `documentsUnimportDocuments`. A list with one value was sent correctly before.
- **Python: a float in a multipart call raised `TypeError`** ("a bytes-like object is
  required, not 'float'") before anything was sent: `temperature=0.3` in
  `messages_submit_message` and `assistants_submit_assistant`.
- **Python: downloading a file that is not text raised `UnicodeDecodeError`**
  (`documents_get_file`, `files_download_file`). See "Changed" for the new result type.
- **Python: a decimal the Hub sends in scientific notation (`"5.500E-7"`) failed model
  validation.** In 1.4.0 this could hit `BudgetAlert.current_spend`; the new tenant model
  prices (`TenantModelOut`, `CustomModelConfigOut`) and `spaces_key_budget_usd` are read
  the same way. These fields stay strings and are no longer checked against a pattern.

Found while testing 2.0.0 against a Hub, in methods that are new in this release:

- Python: the new download methods return `bytes` (`v1_read_artifact`,
  `v1_preview_artifact`, `v1_download_space_file`, `v1_preview_space_file`,
  `v1_convert_space_file`, `v1_archive_space_file`, `v1_archive_selected_space_files`,
  `companytemplates_read_company_template_preview`), and `llm_usage_export` returns the
  CSV as `str`. Node callers pass `{ responseType: "arraybuffer" }` for the binary ones.
- `v1CreateSpaceFileComment` / `v1_create_space_file_comment` and
  `v1EditSpaceFileComment` / `v1_edit_space_file_comment` take the comment as a request
  body (a plain object) after the path arguments. The Hub does not declare that body, so
  the methods had none.

### Removed

80 methods that 1.4.0 shipped. They are out of scope for the SDK; they are removed
from the SDK only, the Hub still has the endpoints. Node name / Python name, by class.

Only a platform operator can call these (37):

- `Application`: `applicationsCreateApp` / `applications_create_app`,
  `applicationsDeleteApp` / `applications_delete_app`, `applicationsUpdateApp` /
  `applications_update_app`.
- `ApplicationMarketplace`: `applicationCreateCatalog` / `application_create_catalog`,
  `applicationListCatalog` / `application_list_catalog`, `applicationUpdateCatalog` /
  `application_update_catalog`, `applicationUpdateCatalogState` /
  `application_update_catalog_state`.
- `AssistantMarketplace`: `assistantListCatalog` / `assistant_list_catalog`,
  `marketplaceAttachTool` / `marketplace_attach_tool`, `marketplaceCreateCatalog` /
  `marketplace_create_catalog`, `marketplaceDetachTool` / `marketplace_detach_tool`,
  `marketplaceUpdateCatalog` / `marketplace_update_catalog`, `marketplaceUpdateCatalogState`
  / `marketplace_update_catalog_state`.
- `AuthConnector`: `authUpdateConnector` / `auth_update_connector`, `authUpdateOauthClient`
  / `auth_update_oauth_client`.
- `Default`: `postPostCheck` / `post_post_check`, `statStat` / `stat_stat`.
- `LlmCatalog`: `llmCreateCatalog` / `llm_create_catalog`, `llmDeleteCatalog` /
  `llm_delete_catalog`, `llmUpdateCatalog` / `llm_update_catalog`.
- `LlmSetting`: `llmCreateLlmSettings` / `llm_create_llm_settings`, `llmDeleteLlmSettings` /
  `llm_delete_llm_settings`, `llmTestLlmConnection` / `llm_test_llm_connection`,
  `llmTestTranscriptionConnection` / `llm_test_transcription_connection`,
  `llmUpdateLlmSettings` / `llm_update_llm_settings`.
- `System`: `systemReadSystemSettings` / `system_read_system_settings`,
  `systemUpdateSystemSettings` / `system_update_system_settings`.
- `Tenant`: `tenantsCreateTenantOauthClient` / `tenants_create_tenant_oauth_client`,
  `tenantsDeleteTenantModelsBulk` / `tenants_delete_tenant_models_bulk`,
  `tenantsDeleteTenantOauthClient` / `tenants_delete_tenant_oauth_client`,
  `tenantsPutTenantModelsBulk` / `tenants_put_tenant_models_bulk`,
  `tenantsUpdateTenantOauthClient` / `tenants_update_tenant_oauth_client`,
  `tenantsUpdateTenantOauthSecret` / `tenants_update_tenant_oauth_secret`.
- `Tool`: `toolsCreateTool` / `tools_create_tool`, `toolsDeleteTool` / `tools_delete_tool`,
  `toolsUpdateTool` / `tools_update_tool`.
- `User`: `usersRelinkSso` / `users_relink_sso`.

These serve the Hub's web app: sign-in and password pages, browser redirects, and screens
of the web app (32):

- `Atlassian`: `integrationsSetAtlassianCloudId` / `integrations_set_atlassian_cloud_id`.
- `Auth`: `authConfirmEmail` / `auth_confirm_email`, `authGetEntraScopes` /
  `auth_get_entra_scopes`, `authLogout` / `auth_logout`, `authRequestPasswordReset` /
  `auth_request_password_reset`, `authResetPassword` / `auth_reset_password`,
  `authResetPasswordForm` / `auth_reset_password_form`, `authSendEmailConfirmation` /
  `auth_send_email_confirmation`, `authSsoExchange` / `auth_sso_exchange`, `authSsoInit` /
  `auth_sso_init`, `authSsoResolve` / `auth_sso_resolve`.
- `AuthConnector`: `authGooglePickerToken` / `auth_google_picker_token`,
  `authInitiateAdminConsent` / `auth_initiate_admin_consent`, `authInitiateConsent` /
  `auth_initiate_consent`, `authOauthCallback` / `auth_oauth_callback`.
- `CustomConnector`: `customconnectorsCustomConnectorClientMetadata` /
  `customconnectors_custom_connector_client_metadata`,
  `customconnectorsFinishCustomConnectorSignIn` /
  `customconnectors_finish_custom_connector_sign_in`,
  `customconnectorsSignOutOfCustomConnector` /
  `customconnectors_sign_out_of_custom_connector`,
  `customconnectorsStartCustomConnectorSignIn` /
  `customconnectors_start_custom_connector_sign_in`.
- `Default`: `rootRoot` / `root_root`, `themeGetTheme` / `theme_get_theme`.
- `Invitation`: `invitationsAcceptInvitationComplete` /
  `invitations_accept_invitation_complete`, `invitationsAcceptInvitationForm` /
  `invitations_accept_invitation_form`.
- `Storage`: `storageDownloadFile` / `storage_download_file`.
- `ToolAction`: `toolactionsConnectSharedMailbox` / `toolactions_connect_shared_mailbox`,
  `toolactionsCreateEmailDraft` / `toolactions_create_email_draft`,
  `toolactionsDisconnectSharedMailbox` / `toolactions_disconnect_shared_mailbox`,
  `toolactionsListSharedMailboxes` / `toolactions_list_shared_mailboxes`,
  `toolactionsSearchSharedMailboxes` / `toolactions_search_shared_mailboxes`,
  `toolactionsSendEmailFromDraft` / `toolactions_send_email_from_draft`.
- `User`: `usersResetPassword` / `users_reset_password`, `usersUpsertMyPreferences` /
  `users_upsert_my_preferences`.

Only a platform operator, or the admin of a parent organisation acting on one of its
sub-organisations, can call these; an organisation's own admin is refused (10):

- `Tarif`: `tarifsCreateTarif` / `tarifs_create_tarif`, `tarifsDeleteTarif` /
  `tarifs_delete_tarif`, `tarifsUpdateTarif` / `tarifs_update_tarif`.
- `Tenant`: `tenantsCreateTenant` / `tenants_create_tenant`, `tenantsDeleteTenant` /
  `tenants_delete_tenant`, `tenantsUpdateTenant` / `tenants_update_tenant`,
  `tenantsCreateTenantConnector` / `tenants_create_tenant_connector`,
  `tenantsDeleteTenantConnector` / `tenants_delete_tenant_connector`,
  `tenantsCreateTenantTool` / `tenants_create_tenant_tool`, `tenantsDeleteTenantTool` /
  `tenants_delete_tenant_tool`. To change your own organisation, use
  `tenantsUpdateCurrentTenant` / `tenants_update_current_tenant`.

A service callback, called by the transcription service (1):

- `Transcription`: `transcriptionsTranscriptionCallback` /
  `transcriptions_transcription_callback`.

The classes `Atlassian`, `LlmCatalog`, `LlmSetting`, `Storage`, `System`, `Tarif`, `Tool`
and `ToolAction` had no other methods and are gone. So are 57 models that only the removed
methods used (for example `TokenOut`, `SsoExchangeIn`, `ToolCreate`, `LLMSettingsIn`,
`SystemSettings`, `SendEmailRequest`, `TenantIn`, `TarifIn`), and `ProjectMember`, which the Hub replaced with
`ProjectMemberOut`.

### Not included

67 endpoints that are new in the Hub since 1.4.0 are left out, for the same reasons:

- **Platform operator only (3):** verifying a domain of another tenant, and reading or
  switching a tenant's sandbox network.
- **Platform operator or parent organisation's admin (4):** plugin approvals for an
  organisation (3) and removing an organisation's tariff.
- **Web app only (47):** Spaces live documents, canvases, presence, the Office pane, sandbox
  hosts, reach and auto mode, chat trace (27 endpoints under `/v1/spaces/`); the user's
  notification inbox and preferences (7 under `/v1/notifications/`); confirming the
  signed-in person and approving a device sign-in (5 under `/auth/confirm/` and
  `/auth/device/{user_code}`); "Set up with AI" for assistants (2); support reports (2);
  the live dictation stream, voice sessions, the own profile photo and
  `POST /messages/{message_id}/hil/answering`.
- **Service to service (13):** the agent auth protocol that agent runtimes speak
  (`/agent/...`, `/capability/...`, `/host/...`, `POST /v1/agent-capabilities`).

## 1.4.0

Generated from Hub `v3.0.0-rc.101` (`release` branch). Tested against a Hub on that version.

### Added

- `assistantsMyMemberships` / `assistants_my_memberships`: assistants the caller is a member of.
- `librariesUpdateLibraryGroups`, `projectsUpdateProjectGroups`, `promptsUpdatePromptGroups`
  (Python: `libraries_update_library_groups`, ...): set the user groups that have access.
- `workflowsCancelWorkflowRun` / `workflows_cancel_workflow_run`: stop a pending or running run.
- `chatsConvertChat` / `chats_convert_chat`: export a chat as PDF. Python returns `bytes`;
  Node callers pass `{ responseType: "arraybuffer" }`.
- `llmAgentUsage` / `llm_agent_usage`: usage per agent for a date window.
- `settingsWebSearchEngines` / `settings_web_search_engines`, and the settings fields
  `web_search_engine`, `sharepoint_anonymous_links`, `sharepoint_external_invites`.
- `authGetEntraGroup` / `auth_get_entra_group`: one Entra directory group.
- `wellKnownJwks` / `well_known_jwks` (class `WellKnown`): the Hub's public JWK Set.
- Marketplace applications and assistants: `departments`, `industries`, `use_cases`.
- `supports_google_grounding` on LLM catalog entries, `admin_consent_available` on
  connector status, `description` and `send_identity` on custom connectors,
  `assistant_public_id` on `UsageQueryRequest`.

### Changed

- **Node: `documentsUnimportDocuments` has a new `libraryId` argument before `options`.**
  A call that passes all seven earlier arguments plus `options` must add `undefined`
  for `libraryId`.
- `IdleAssistant.assistant_id` is replaced by `assistant_public_id` (Hub change).

### Not included

- The query parameters Hub added to `/auth/connectors/callback` (`admin_consent`,
  `tenant`, `scope`) and `/auth/sso/{slug}/{provider}/init` (`email`, `force_login`).
  Both are browser redirect targets, and the parameters would have shifted Node's
  `options` argument.

## 1.3.1

Generated from Hub `v3.0.0-rc.47` (`release` branch). Fixes regressions in 1.3.0.
(Correction: an earlier version of this entry said rc.47 lets `authExchangeToken` /
`auth_exchange_token` authenticate with the API key. It does not: the exchange still needs a
signed-in Hub session, and an API key alone gets `401 Token is invalid`.)
Upgrade from 1.3.0 is recommended; code written for 1.2.1 works again unchanged.

### Fixed

- **Node: `apiKey` as a string returned 400 on every call.** 1.3.0 also sent the
  key as an `X-Entra-Access-Token` header. The SDK now sends only `X-API-KEY`.
  The Python README no longer shows the `EntraAccessToken` line.
- **`v1ChatCompletions` / `v1_chat_completions` could not send a body.** They now
  take the OpenAI request body as their first argument:
  `v1ChatCompletions({ model, messages })`, `v1_chat_completions({"model": ..., "messages": [...]})`.
- **`reasoning_effort` accepts `"low"`, `"medium"`, `"high"`, `"auto"` and `null`
  again.** In 1.3.0, Python rejected `MessageIn(reasoning_effort="low")` and the
  enum value, and Node rejected `null`. The type is now `ReasoningEffortOrAutoEnum`.
- **Node: `workflowsStreamRunEvents(workflowId, runId, options)` is back to the
  1.2.1 signature.** In 1.3.0 the third argument became `after`, so a 1.2.1 call
  put the options, including the stream token, into the URL. To resume from an
  event id in Node, pass `{ params: { after: <id> } }` in the options.
- **The API key is no longer forwarded on a redirect to another host.** Both
  SDKs now strip `X-API-KEY`, `X-Entra-Access-Token`, `Authorization` and
  `Cookie` when a redirect leaves the original host (present since 1.2.1 or earlier).
- **Node: printing an axios error no longer shows the API key.** Credential
  headers are redacted on the error, and the raw request object is hidden from
  `console.log` output (it is still readable as `error.request`).
- **Python: `Model.from_dict(...)` no longer sends unset fields as `null`.** A
  PATCH built with `LibraryUpdateIn.from_dict({"name": "x"})` (also `ChatIn`,
  `AssistantIn`, ...) nulled every other field, and the Hub answered 500. Only the
  keys you pass are sent now; an explicit `None` is still sent as `null`.

### Removed

- `ReasoningEffort` (the 1.3.0 wrapper type). Use `ReasoningEffortOrAutoEnum` or a plain string.
- The `after` parameter of `workflowsStreamRunEvents` / `workflows_stream_run_events`
  (added in 1.3.0). Python callers cannot pass it in 1.3.1.
- The `cookie_name` query parameter Hub rc.47 added to `/auth/exchange/token`. It is
  for browser sessions, and it would have shifted Node's `options` argument the same way.

## 1.3.0

Generated from Hub `v3.0.0-rc.46`. Adds `/v1/models` and `/v1/chat/completions`
(OpenAI-compatible), custom connector OAuth sign-in and detection, Google picker
token, admin connector credential removal, role holder reassignment and SSO relink.
Has the regressions listed under 1.3.1; do not use.
