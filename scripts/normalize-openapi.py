#!/usr/bin/env python3
# Normalizes the Hub's OpenAPI spec before it is fed to openapi-generator-cli 7.21.0.
# Every rule here fixes something the generator would otherwise get wrong for SDK
# users. The Hub spec itself is not edited; this runs on a copy at regen time.
#
# 1. Binary fields (generator #23095, delete once fixed upstream):
#      {type:"string", contentMediaType:"application/octet-stream"} -> {type:"string", format:"binary"}
#      anyOf:[<array of the above>, {type:"null"}]                  -> <array of the above>
# 2. Enum query/path parameters that `$ref` an enum schema are inlined, so the
#    generator emits a plain `str` (Python) / string-literal union (Node) and sends
#    the value as-is. With the `$ref`, the Python generator types them `Any` and
#    calls `.value`, which crashes on a plain string. Also unwraps
#    anyOf:[<enum ref>, null].
# 3. Endpoints that return files are declared `application/json` (or a media type
#    with no schema) in the spec but serve binary. Their 200 response is set to
#    `application/octet-stream` (BINARY_RESPONSE_OPERATIONS) so the Python client
#    returns `bytes`; before, it decoded the body as UTF-8 text (UnicodeDecodeError
#    on a PDF or a zip) or returned None. Node callers pass
#    `{ responseType: "arraybuffer" }`. Downloads that are always text keep their
#    media type and get a string schema (TEXT_RESPONSE_OPERATIONS), so Python
#    returns `str`. A listed operation that is not in the spec stops the script.
# 4. The `File` API tag is renamed `Files`: in the Node SDK a class named `File`
#    shadows the web `File` type, so upload methods typed `Array<File>` were wrong.
# 5. Only the `X-API-KEY` and OAuth2 schemes are kept. The Hub also declares
#    `EntraAccessToken` (an apiKey scheme on `X-Entra-Access-Token`) and
#    `HTTPBearer`. The Node generator sends `configuration.apiKey` to every
#    apiKey scheme, so a plain API key also went out as an Entra token and the
#    Hub answered 400. The /v1 endpoints accept `X-API-KEY` too.
# 6. Nullable unions of a string-enum `$ref` plus string consts
#    (`anyOf: [<ReasoningEffortEnum>, {const: "auto"}, null]`) become one
#    nullable enum. Otherwise the generator emits a wrapper type that rejects
#    plain strings in Python ("low") and rejects null in Node.
# 7. Request bodies the Hub reads by hand and does not declare get a free-form
#    JSON object body (REQUEST_BODY_OVERRIDES), so the method takes a body.
#    A listed operation that is not in the spec stops the script.
# 8. Query parameters added after a release are dropped from the SDK when they
#    shift Node's positional `options` argument (DROPPED_PARAMETERS). A 1.2.1
#    call `workflowsStreamRunEvents(wf, run, { headers })` would otherwise send
#    the options object, stream token included, as `?after=` in the URL.
# 9. Operation ids the generator cannot turn into a usable method name are
#    replaced (OPERATION_ID_OVERRIDES), and duplicate tags on an operation are
#    removed. The Hub emits `.wellknown_jwks`, which became the private-looking
#    `_wellknown_jwks` in Python.
# 10. Operations the SDK does not ship are deleted from `paths`
#    (DROPPED_OPERATIONS): the ones only a platform operator can call (or a
#    parent organisation's admin on a sub-organisation), the
#    ones that serve the Hub's web app, and service-to-service calls. A path
#    item with no operation left goes with them. Component schemas only those
#    operations used are pruned, so the SDK has no orphan models; a schema a
#    kept operation still reaches, directly or through another schema, is
#    never touched, and schemas that were already unreferenced in the Hub
#    spec stay (they shipped as models before).
#    The rule stops with an error when a listed operation is not in the spec:
#    after a Hub rename the old entry would match nothing and the endpoint
#    would come back into the SDK unnoticed. Fix the table, then rerun.
#    Operations that are new since docs/openapi.json (the previous release)
#    and not in the table are listed as a warning: decide for each whether it
#    ships.
# 11. Form fields listed in FORM_FIELD_ORDER come first in their request body,
#    so the positional arguments keep the order of the previous release. Hub
#    4.0 made `username` and `password` of `POST /auth/token` optional, which
#    moved them behind the header arguments: a 1.4.0 call
#    `authLogin(email, password)` would have sent the password as the
#    `X-Forwarded-For` header. The headers and the cookie of that operation
#    are dropped by rule 8 for the same reason.
# 12. Decimal fields lose their `pattern`. The Hub (pydantic) describes a Decimal
#    as a string with a pattern that only allows plain digits, but it sends small
#    values in scientific notation ("5.500E-7"). The Python models enforce the
#    pattern, so reading a tenant model's token prices raised a validation
#    error. The field stays a string; the Hub accepts both notations as input.
# 13. Array fields of form bodies (multipart and urlencoded) are sent as one
#    field per value (`encoding: {style: form, explode: true}`). The Hub reads
#    every list form field that way (`library_ids=a`, `library_ids=b`); the
#    generator's default is one comma-joined field, which the Hub rejects (422)
#    as soon as there are two values. File arrays are not touched.
#
# Usage: python3 scripts/normalize-openapi.py <input.json> <output.json>

import json
import sys
from pathlib import Path


def is_octet_string(node):
    return (
        isinstance(node, dict)
        and node.get("type") == "string"
        and node.get("contentMediaType") == "application/octet-stream"
    )


def is_binary_array(node):
    return (
        isinstance(node, dict)
        and node.get("type") == "array"
        and is_octet_string(node.get("items"))
    )


def normalize(node):
    if isinstance(node, dict):
        if is_octet_string(node):
            new = {k: v for k, v in node.items() if k != "contentMediaType"}
            new["format"] = "binary"
            return new

        any_of = node.get("anyOf")
        if isinstance(any_of, list) and len(any_of) == 2:
            non_null = [b for b in any_of if not (isinstance(b, dict) and b.get("type") == "null")]
            null_branch = [b for b in any_of if isinstance(b, dict) and b.get("type") == "null"]
            if len(non_null) == 1 and len(null_branch) == 1 and is_binary_array(non_null[0]):
                merged = {k: v for k, v in node.items() if k != "anyOf"}
                merged.update(normalize(non_null[0]))
                return merged

        return {k: normalize(v) for k, v in node.items()}

    if isinstance(node, list):
        return [normalize(v) for v in node]

    return node



# Endpoints whose 200 response is a file download. The Hub declares them as
# application/json; the generator must see them as binary.
BINARY_RESPONSE_OPERATIONS = {
    ("get", "/messages/{message_id}/convert"),
    # Declared `application/pdf` with no schema; Python returned None.
    ("get", "/chats/{chat_id}/convert"),
    # Declared `image/png` and `image/jpeg` with no schema; Python returned None.
    ("get", "/company-templates/{file_type}/preview"),
    # The stored file, with its own content type. Declared as untyped JSON, so
    # Python decoded the bytes as text: fine for a .txt, a crash for a PDF.
    ("get", "/documents/{document_id}"),
    ("get", "/files/{file_id}"),
    ("get", "/v1/artifacts/{artifact_id}/{version_id}/content"),
    ("get", "/v1/spaces/{space_id}/files/raw"),
    # Always a PDF.
    ("get", "/v1/artifacts/{artifact_id}/{version_id}/preview"),
    ("get", "/v1/spaces/{space_id}/files/preview"),
    ("post", "/v1/spaces/{space_id}/files/convert"),
    # Always a zip.
    ("get", "/v1/spaces/{space_id}/files/archive"),
    ("post", "/v1/spaces/{space_id}/files/archive-selection"),
}

# {(method, path): media type} of downloads that are always text (rule 3). The
# Hub declares the media type with no schema, so Python returned None.
TEXT_RESPONSE_OPERATIONS = {
    ("post", "/llm/usage/export"): "text/csv",
}

# API tags to rename before generation: {spec tag: SDK class name}.
TAG_RENAMES = {"File": "Files"}

# Security schemes the SDK keeps; every other scheme is removed (rule 5).
KEPT_SECURITY_SCHEMES = {"APIKeyHeader", "OAuth2PasswordBearer"}

# Operations whose JSON body the Hub parses by hand (rule 7).
REQUEST_BODY_OVERRIDES = {
    ("post", "/v1/chat/completions"): {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "additionalProperties": True,
                    "description": "OpenAI Chat Completions request body. `model` (an id "
                                   "from GET /v1/models) and `messages` are required.",
                }
            }
        },
    },
    # The Hub passes these two bodies on to the workspace service unread, so
    # there is no model to point at; the fields are the ones the service takes.
    ("post", "/v1/spaces/{space_id}/file-comments"): {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "additionalProperties": True,
                    "description": "The comment. `file_key` (the file's workspace path), "
                                   "`comment_id` (a new id you choose: `cm-` and 32 hex "
                                   "characters) and `body` (the text) are required. A new "
                                   "thread also takes `anchor`, the quoted passage: an object "
                                   "with `quote`, `prefix`, `suffix`, `start`, `page` and "
                                   "`rects`. A reply takes `thread_id`, the `comment_id` of "
                                   "the thread's first comment, and no anchor.",
                }
            }
        },
    },
    ("patch", "/v1/spaces/{space_id}/file-comments/{comment_id}"): {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "additionalProperties": True,
                    "description": "Either `body` (the new text of a comment you wrote) or "
                                   "`resolved` (true or false, on a thread's first comment).",
                }
            }
        },
    },
}

# The pattern pydantic puts on every Decimal it describes as a string (rule 12).
DECIMAL_PATTERN = r"^(?!^[-+.]*$)[+-]?0*\d*\.?\d*$"

# Request body media types that carry form fields (rule 13).
FORM_MEDIA_TYPES = ("multipart/form-data", "application/x-www-form-urlencoded")

# {(method, path): {parameter names}} removed from the SDK (rule 8).
DROPPED_PARAMETERS = {
    ("post", "/workflows/{workflow_id}/runs/{run_id}/events"): {"after"},
    # Added in Hub rc.47; would turn authExchangeToken(appId, options) into
    # (appId, cookieName, options). Browser-session only, not needed by SDK users.
    ("post", "/auth/exchange/token"): {"cookie_name"},
    # Added after Hub rc.47. Both are browser redirect targets, not SDK calls;
    # the new parameters would shift `options` in the Node methods.
    ("get", "/auth/connectors/callback"): {"admin_consent", "tenant", "scope"},
    ("get", "/auth/sso/{slug}/{provider}/init"): {"email", "force_login"},
    # Hub 4.0 put these in front of `username` and `password` (see rule 11).
    # A browser or proxy sets them, not an SDK caller.
    ("post", "/auth/token"): {"user-agent", "x-forwarded-for", "session_id"},
}

# {(method, path): [form fields that come first, in this order]} (rule 11).
FORM_FIELD_ORDER = {
    ("post", "/auth/token"): ["username", "password"],
}

# {spec operationId: SDK operationId} (rule 9).
OPERATION_ID_OVERRIDES = {".wellknown_jwks": "well_known_jwks"}

# {(method, path)} left out of the SDK and of docs/openapi.json (rule 10).
# SDK 1.4.0 shipped 70 of them; they were removed in 2.0.0.
DROPPED_OPERATIONS = {
    # Only a platform operator can call these. (40)
    ("post", "/applications/"),
    ("delete", "/applications/{app_id}"),
    ("patch", "/applications/{app_id}"),
    ("patch", "/auth/connectors/oauth-clients/{oauth_client_id}"),
    ("patch", "/auth/connectors/{connector_id}"),
    ("post", "/llm/catalog"),
    ("delete", "/llm/catalog/{catalog_id}"),
    ("patch", "/llm/catalog/{catalog_id}"),
    ("post", "/llm/settings"),
    ("post", "/llm/settings/test"),
    ("post", "/llm/settings/test/transcription"),
    ("delete", "/llm/settings/{settings_id}"),
    ("patch", "/llm/settings/{settings_id}"),
    ("get", "/marketplace/application/catalog/"),
    ("post", "/marketplace/application/catalog/"),
    ("patch", "/marketplace/application/catalog/{catalog_id}"),
    ("patch", "/marketplace/application/catalog/{catalog_id}/state"),
    ("get", "/marketplace/assistant/catalog/"),
    ("post", "/marketplace/assistant/catalog/"),
    ("patch", "/marketplace/assistant/catalog/{catalog_id}"),
    ("patch", "/marketplace/assistant/catalog/{catalog_id}/state"),
    ("delete", "/marketplace/assistant/catalog/{catalog_id}/tools/{tool_id}"),
    ("post", "/marketplace/assistant/catalog/{catalog_id}/tools/{tool_id}"),
    ("post", "/post"),
    ("get", "/stat"),
    ("get", "/system/settings"),
    ("patch", "/system/settings"),
    ("delete", "/tenants/models/{model_id}/bulk"),
    ("put", "/tenants/models/{model_id}/bulk"),
    ("post", "/tenants/{tenant_id}/domains/{domain}/verify"),
    ("delete", "/tenants/{tenant_id}/oauth-clients/{oauth_client_id}"),
    ("patch", "/tenants/{tenant_id}/oauth-clients/{oauth_client_id}"),
    ("post", "/tenants/{tenant_id}/oauth-clients/{oauth_client_id}"),
    ("put", "/tenants/{tenant_id}/oauth-clients/{oauth_client_id}/secret"),
    ("get", "/tenants/{tenant_id}/sandbox-network"),
    ("put", "/tenants/{tenant_id}/sandbox-network"),
    ("post", "/tools/"),
    ("delete", "/tools/{tool_id}"),
    ("patch", "/tools/{tool_id}"),
    ("post", "/users/{survivor_user_id}/relink-sso"),
    # These serve the Hub's web app: sign-in pages, browser redirects, its own screens. (79)
    ("get", "/"),
    ("post", "/assistants/setup/draft"),
    ("post", "/assistants/setup/reply"),
    ("get", "/auth/confirm-email"),
    ("post", "/auth/confirm/password"),
    ("get", "/auth/confirm/sso"),
    ("post", "/auth/confirm/sso"),
    ("get", "/auth/connectors/callback"),
    ("get", "/auth/connectors/google/picker-token"),
    ("get", "/auth/connectors/{connector_id}/consent"),
    ("get", "/auth/connectors/{connector_id}/consent/admin"),
    ("get", "/auth/device/{user_code}"),
    ("post", "/auth/device/{user_code}"),
    ("get", "/auth/entra/scopes"),
    ("post", "/auth/logout"),
    ("post", "/auth/request-password-reset"),
    ("get", "/auth/reset-password"),
    ("post", "/auth/reset-password"),
    ("post", "/auth/send-email-confirmation"),
    ("get", "/auth/sso/resolve"),
    ("post", "/auth/sso/{slug}/{provider}/exchange"),
    ("get", "/auth/sso/{slug}/{provider}/init"),
    ("get", "/custom-connectors/oauth/callback"),
    ("get", "/custom-connectors/oauth/client-metadata.json"),
    ("delete", "/custom-connectors/{public_id}/oauth"),
    ("post", "/custom-connectors/{public_id}/oauth/start"),
    ("put", "/integrations/atlassian/{connector_id}/cloudid"),
    ("get", "/invitations/accept"),
    ("post", "/invitations/accept"),
    ("post", "/messages/{message_id}/hil/answering"),
    ("get", "/storage/{path}"),
    ("post", "/support/reports"),
    ("post", "/support/reports/with-screenshots"),
    ("get", "/theme"),
    ("post", "/tool-actions/email/draft"),
    ("post", "/tool-actions/email/send"),
    ("get", "/tool-actions/email/shared-mailboxes"),
    ("post", "/tool-actions/email/shared-mailboxes"),
    ("get", "/tool-actions/email/shared-mailboxes/search"),
    ("delete", "/tool-actions/email/shared-mailboxes/{address}"),
    ("post", "/transcriptions/stream"),
    ("get", "/users/me/photo"),
    ("patch", "/users/me/preferences"),
    ("post", "/users/passwd"),
    ("get", "/v1/notifications/catalog"),
    ("get", "/v1/notifications/email-delay"),
    ("put", "/v1/notifications/email-delay"),
    ("get", "/v1/notifications/preferences"),
    ("put", "/v1/notifications/preferences"),
    ("post", "/v1/notifications/read"),
    ("post", "/v1/notifications/read-all"),
    ("get", "/v1/spaces/attachment-limits"),
    ("get", "/v1/spaces/consult-agents"),
    ("get", "/v1/spaces/hosts"),
    ("post", "/v1/spaces/login-asks/{ask_id}"),
    ("get", "/v1/spaces/models"),
    ("post", "/v1/spaces/{space_id}/attachments/parts"),
    ("delete", "/v1/spaces/{space_id}/auto-mode"),
    ("put", "/v1/spaces/{space_id}/auto-mode"),
    ("get", "/v1/spaces/{space_id}/connections"),
    ("post", "/v1/spaces/{space_id}/docs/canvases"),
    ("post", "/v1/spaces/{space_id}/docs/open"),
    ("get", "/v1/spaces/{space_id}/docs/stream"),
    ("delete", "/v1/spaces/{space_id}/docs/subscriptions/{subscription}"),
    ("post", "/v1/spaces/{space_id}/docs/updates"),
    ("get", "/v1/spaces/{space_id}/hosts"),
    ("delete", "/v1/spaces/{space_id}/hosts/{host}"),
    ("put", "/v1/spaces/{space_id}/hosts/{host}"),
    ("put", "/v1/spaces/{space_id}/open-web"),
    ("get", "/v1/spaces/{space_id}/pane/requests"),
    ("post", "/v1/spaces/{space_id}/pane/results"),
    ("post", "/v1/spaces/{space_id}/presence/sessions"),
    ("get", "/v1/spaces/{space_id}/reach"),
    ("delete", "/v1/spaces/{space_id}/reach/{grant_id}"),
    ("get", "/v1/spaces/{space_id}/trace"),
    ("get", "/v1/spaces/{space_id}/trace/details"),
    ("get", "/v1/spaces/{space_id}/turned-off"),
    ("put", "/v1/spaces/{space_id}/turned-off"),
    ("post", "/voice/sessions"),
    # Service to service: callbacks and the agent auth protocol. (14)
    ("post", "/agent/operations/{capability}"),
    ("post", "/agent/reactivate"),
    ("post", "/agent/register"),
    ("post", "/agent/request-capability"),
    ("post", "/agent/revoke"),
    ("post", "/agent/rotate-key"),
    ("get", "/agent/status"),
    ("get", "/capability/describe"),
    ("get", "/capability/list"),
    ("get", "/capability/openapi.json"),
    ("post", "/host/revoke"),
    ("post", "/host/rotate-key"),
    ("post", "/transcriptions/callback"),
    ("post", "/v1/agent-capabilities"),
    # A platform operator, or the admin of a parent organisation acting on one
    # of its sub-organisations. An organisation's own admin is refused. (14)
    ("post", "/tarifs/"),
    ("delete", "/tarifs/{tarif_id}"),
    ("patch", "/tarifs/{tarif_id}"),
    ("post", "/tenants/"),
    ("delete", "/tenants/{tenant_id}"),
    ("patch", "/tenants/{tenant_id}"),
    ("delete", "/tenants/{tenant_id}/connectors/{connector_id}"),
    ("post", "/tenants/{tenant_id}/connectors/{connector_id}"),
    ("get", "/tenants/{tenant_id}/plugins/approvals"),
    ("delete", "/tenants/{tenant_id}/plugins/{tool_id}/approval"),
    ("put", "/tenants/{tenant_id}/plugins/{tool_id}/approval"),
    ("delete", "/tenants/{tenant_id}/tarif"),
    ("delete", "/tenants/{tenant_id}/tools/{tool_id}"),
    ("post", "/tenants/{tenant_id}/tools/{tool_id}"),
}

# The spec of the previous release; new operations are reported against it.
PREVIOUS_SPEC = Path(__file__).resolve().parent.parent / "docs" / "openapi.json"


def _operations(spec):
    for path, methods in spec.get("paths", {}).items():
        for method, op in methods.items():
            if isinstance(op, dict) and method in ("get", "post", "put", "patch", "delete"):
                yield method, path, op


def inline_enum_params(spec):
    schemas = spec.get("components", {}).get("schemas", {})
    count = 0
    for _, _, op in _operations(spec):
        for prm in op.get("parameters", []):
            sc = prm.get("schema", {})
            ref = sc.get("$ref")
            if not ref and isinstance(sc.get("anyOf"), list):
                non_null = [b for b in sc["anyOf"] if b.get("type") != "null"]
                if len(non_null) == 1 and "$ref" in non_null[0]:
                    ref = non_null[0]["$ref"]
            if not ref:
                continue
            target = schemas.get(ref.split("/")[-1], {})
            if "enum" not in target:
                continue
            prm["schema"] = {k: v for k, v in target.items() if k in ("type", "enum", "description")}
            count += 1
    return count


def binary_responses(spec):
    _require_listed(spec, BINARY_RESPONSE_OPERATIONS, "BINARY_RESPONSE_OPERATIONS")
    _require_listed(spec, TEXT_RESPONSE_OPERATIONS, "TEXT_RESPONSE_OPERATIONS")
    count = 0
    for method, path, op in _operations(spec):
        if "200" not in op.get("responses", {}):
            continue
        if (method, path) in BINARY_RESPONSE_OPERATIONS:
            op["responses"]["200"]["content"] = {
                "application/octet-stream": {"schema": {"type": "string", "format": "binary"}}
            }
            count += 1
        elif (method, path) in TEXT_RESPONSE_OPERATIONS:
            op["responses"]["200"]["content"] = {
                TEXT_RESPONSE_OPERATIONS[(method, path)]: {"schema": {"type": "string"}}
            }
            count += 1
    return count


def rename_tags(spec):
    count = 0
    for _, _, op in _operations(spec):
        tags = op.get("tags", [])
        new = [TAG_RENAMES.get(t, t) for t in tags]
        if new != tags:
            op["tags"] = new
            count += 1
    for tag in spec.get("tags", []):
        if tag.get("name") in TAG_RENAMES:
            tag["name"] = TAG_RENAMES[tag["name"]]
    return count


def restrict_security(spec):
    comps = spec.setdefault("components", {})
    schemes = comps.get("securitySchemes", {})
    dropped = set(schemes) - KEPT_SECURITY_SCHEMES
    comps["securitySchemes"] = {n: s for n, s in schemes.items() if n not in dropped}
    for _, _, op in _operations(spec):
        if "security" not in op:
            continue
        kept = [{k: v for k, v in req.items() if k not in dropped} for req in op["security"]]
        kept = [req for req in kept if req]
        if kept:
            op["security"] = kept
        else:
            op.pop("security")
    return len(dropped)


def merge_enum_unions(spec):
    schemas = spec.get("components", {}).get("schemas", {})
    count = 0

    def visit(node):
        nonlocal count
        if isinstance(node, list):
            for v in node:
                visit(v)
            return
        if not isinstance(node, dict):
            return
        any_of = node.get("anyOf")
        if isinstance(any_of, list):
            nulls = [b for b in any_of if b.get("type") == "null"]
            refs = [b for b in any_of if "$ref" in b]
            consts = [b for b in any_of if b.get("type") == "string" and "const" in b]
            if len(refs) == 1 and consts and len(refs) + len(consts) + len(nulls) == len(any_of):
                ref_name = refs[0]["$ref"].split("/")[-1]
                target = schemas.get(ref_name, {})
                if target.get("type") == "string" and "enum" in target:
                    extra = [c["const"] for c in consts]
                    base = ref_name.removesuffix("Enum")
                    name = base + "Or" + "".join(e.title() for e in extra) + "Enum"
                    schemas.setdefault(name, {
                        "type": "string",
                        "enum": target["enum"] + [e for e in extra if e not in target["enum"]],
                        "title": name,
                        "description": target.get("description", ""),
                    })
                    branch = {"$ref": f"#/components/schemas/{name}"}
                    node["anyOf"] = [branch] + nulls
                    count += 1
        for v in list(node.values()):
            visit(v)

    visit(spec)
    return count


def override_request_bodies(spec):
    _require_listed(spec, REQUEST_BODY_OVERRIDES, "REQUEST_BODY_OVERRIDES")
    count = 0
    for method, path, op in _operations(spec):
        body = REQUEST_BODY_OVERRIDES.get((method, path))
        if body and "requestBody" not in op:
            op["requestBody"] = json.loads(json.dumps(body))
            count += 1
    return count


def drop_parameters(spec):
    count = 0
    for method, path, op in _operations(spec):
        names = DROPPED_PARAMETERS.get((method, path))
        if names:
            before = len(op.get("parameters", []))
            op["parameters"] = [p for p in op.get("parameters", []) if p.get("name") not in names]
            count += before - len(op["parameters"])
    return count


def order_form_fields(spec):
    count = 0
    schemas = spec.get("components", {}).get("schemas", {})
    for method, path, op in _operations(spec):
        first = FORM_FIELD_ORDER.get((method, path))
        if not first:
            continue
        for media in op.get("requestBody", {}).get("content", {}).values():
            schema = media.get("schema", {})
            if "$ref" in schema:
                schema = schemas[schema["$ref"].rsplit("/", 1)[-1]]
            props = schema.get("properties", {})
            missing = [n for n in first if n not in props]
            if missing:
                sys.exit(f"FORM_FIELD_ORDER: {method.upper()} {path} has no form field {missing}")
            schema["properties"] = {**{n: props[n] for n in first},
                                    **{n: v for n, v in props.items() if n not in first}}
            count += 1
    return count


def drop_decimal_patterns(spec):
    count = 0

    def visit(node):
        nonlocal count
        if isinstance(node, list):
            for v in node:
                visit(v)
        elif isinstance(node, dict):
            if node.get("type") == "string" and node.get("pattern") == DECIMAL_PATTERN:
                del node["pattern"]
                count += 1
            for v in node.values():
                visit(v)

    visit(spec)
    return count


def explode_form_arrays(spec):
    count = 0
    schemas = spec.get("components", {}).get("schemas", {})
    for _method, _path, op in _operations(spec):
        for media_type, media in op.get("requestBody", {}).get("content", {}).items():
            if media_type not in FORM_MEDIA_TYPES:
                continue
            schema = media.get("schema", {})
            if "$ref" in schema:
                schema = schemas[schema["$ref"].rsplit("/", 1)[-1]]
            for name, prop in schema.get("properties", {}).items():
                branches = [b for b in prop.get("anyOf", [prop]) if b.get("type") == "array"]
                if not branches or branches[0].get("items", {}).get("format") == "binary":
                    continue
                media.setdefault("encoding", {})[name] = {"style": "form", "explode": True}
                count += 1
    return count


def fix_operation_ids(spec):
    count = 0
    for _method, _path, op in _operations(spec):
        new_id = OPERATION_ID_OVERRIDES.get(op.get("operationId"))
        if new_id:
            op["operationId"] = new_id
            count += 1
        tags = op.get("tags")
        if tags and len(set(tags)) != len(tags):
            op["tags"] = list(dict.fromkeys(tags))
    return count


def _require_listed(spec, table, table_name):
    present = {(method, path) for method, path, _ in _operations(spec)}
    missing = sorted(set(table) - present, key=lambda k: (k[1], k[0]))
    if missing:
        print(f"error: {len(missing)} operation(s) in {table_name} are not in the spec.", file=sys.stderr)
        print("  Renamed or removed in the Hub? Fix the table, then rerun:", file=sys.stderr)
        for method, path in missing:
            print(f"    {method.upper()} {path}", file=sys.stderr)
        sys.exit(1)


_SCHEMA_REF = "#/components/schemas/"


def _schema_refs(node, out):
    # Every string that points at a component schema counts, not only `$ref`
    # values, so a discriminator `mapping` keeps its targets too.
    if isinstance(node, dict):
        for v in node.values():
            _schema_refs(v, out)
    elif isinstance(node, list):
        for v in node:
            _schema_refs(v, out)
    elif isinstance(node, str) and node.startswith(_SCHEMA_REF):
        out.add(node[len(_SCHEMA_REF):])


def _reachable_schemas(spec):
    schemas = spec.get("components", {}).get("schemas", {})
    todo = set()
    for key, value in spec.items():
        if key != "components":
            _schema_refs(value, todo)
    for key, value in spec.get("components", {}).items():
        if key != "schemas":
            _schema_refs(value, todo)
    seen = set()
    while todo:
        name = todo.pop()
        if name in seen or name not in schemas:
            continue
        seen.add(name)
        _schema_refs(schemas[name], todo)
    return seen


def drop_operations(spec):
    _require_listed(spec, DROPPED_OPERATIONS, "DROPPED_OPERATIONS")
    before = _reachable_schemas(spec)
    tags_before = {t for _, _, op in _operations(spec) for t in op.get("tags", [])}

    paths = spec.get("paths", {})
    for method, path in DROPPED_OPERATIONS:
        del paths[path][method]
        if not any(m in paths[path] for m in ("get", "post", "put", "patch", "delete")):
            del paths[path]

    # Only schemas the dropped operations were the last users of are pruned:
    # reachable before, not reachable now.
    schemas = spec.get("components", {}).get("schemas", {})
    orphaned = before - _reachable_schemas(spec)
    for name in orphaned:
        del schemas[name]

    tags_gone = tags_before - {t for _, _, op in _operations(spec) for t in op.get("tags", [])}
    if "tags" in spec:
        spec["tags"] = [t for t in spec["tags"] if t.get("name") not in tags_gone]
    return len(DROPPED_OPERATIONS), len(orphaned)


def new_operations(spec):
    """Operations that ship and were not in the previous release."""
    try:
        with open(PREVIOUS_SPEC) as f:
            previous = {(method, path) for method, path, _ in _operations(json.load(f))}
    except (OSError, ValueError):
        return None
    return sorted(
        (
            (method, path)
            for method, path, _ in _operations(spec)
            if (method, path) not in previous
        ),
        key=lambda k: (k[1], k[0]),
    )


def main():
    if len(sys.argv) != 3:
        print("usage: normalize-openapi.py <input.json> <output.json>", file=sys.stderr)
        sys.exit(2)

    src, dst = sys.argv[1], sys.argv[2]
    with open(src) as f:
        spec = json.load(f)

    normalized = normalize(spec)
    # Rule 10 runs before the other rules: rule 2 inlines enum parameters, and
    # an enum only a dropped operation used would no longer look referenced by it.
    dropped, pruned = drop_operations(normalized)
    stats = {
        "enum params inlined": inline_enum_params(normalized),
        "binary responses": binary_responses(normalized),
        "tags renamed": rename_tags(normalized),
        "security schemes dropped": restrict_security(normalized),
        "enum unions merged": merge_enum_unions(normalized),
        "request bodies added": override_request_bodies(normalized),
        "parameters dropped": drop_parameters(normalized),
        "operation ids fixed": fix_operation_ids(normalized),
        "form bodies reordered": order_form_fields(normalized),
        "decimal patterns dropped": drop_decimal_patterns(normalized),
        "form array fields exploded": explode_form_arrays(normalized),
        "operations dropped": dropped,
        "schemas pruned": pruned,
    }
    added = new_operations(normalized)

    with open(dst, "w") as f:
        json.dump(normalized, f, indent=2)
        f.write("\n")

    before = json.dumps(spec).count('"contentMediaType"')
    after = json.dumps(normalized).count('"contentMediaType"')
    print(f"normalized {src} -> {dst}", file=sys.stderr)
    print(f"  contentMediaType occurrences: {before} -> {after}", file=sys.stderr)
    for k, v in stats.items():
        print(f"  {k}: {v}", file=sys.stderr)
    total = sum(1 for _ in _operations(normalized))
    deprecated = sum(1 for _, _, op in _operations(normalized) if op.get("deprecated"))
    print(f"  operations in the SDK: {total} ({deprecated} deprecated by the Hub)", file=sys.stderr)
    if added is None:
        print(f"warning: {PREVIOUS_SPEC} not readable, new operations not checked", file=sys.stderr)
    elif added:
        print(
            f"warning: {len(added)} operation(s) are new since docs/{PREVIOUS_SPEC.name} and not in "
            "DROPPED_OPERATIONS. They ship in the SDK; check each one:",
            file=sys.stderr,
        )
        for method, path in added:
            print(f"    {method.upper()} {path}", file=sys.stderr)


if __name__ == "__main__":
    main()
