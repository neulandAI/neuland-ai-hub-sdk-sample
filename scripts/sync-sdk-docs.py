#!/usr/bin/env python3
"""Sync generated SDK markdown into the Mintlify docs tree.

The OpenAPI Generator emits a `docs/` folder per SDK (one markdown file per API
tag and per model). Those files live outside the Mintlify content root and get
wiped on every regen, so this script copies them into `docs/sdk/<lang>/reference/`
as Mintlify-ready `.mdx` and rebuilds the navigation in `docs/docs.json`.

To keep the SDK reference readable, the navigation is organized **by resource**
(API tag), mirroring the API Reference tab: one collapsible group per resource,
each listing its methods page followed by its own models. The model-to-resource
mapping is derived from `docs/openapi.json` so it stays correct across regens.
Models that no operation references directly land in a "Shared Models" group.

It is idempotent: the reference directories and the managed navigation groups
are rebuilt from scratch on every run. Run it after regenerating the SDKs
(see MAINTAINING.md). Pure stdlib — no dependencies.
"""
from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_ROOT = REPO_ROOT / "docs"
DOCS_JSON = DOCS_ROOT / "docs.json"
OPENAPI = DOCS_ROOT / "openapi.json"

# Public base URL to substitute for the generator's `http://localhost` default.
PUBLIC_BASE_URL = "https://api.your-domain.com"
# Public docs site; linked from both SDK READMEs (which ship to PyPI / npm).
DOCS_URL = "https://docs.neuland-hub.ai"

# Read from the manifest rather than hardcoded: the generator writes this name
# (from `npmName=`) into the README heading this script anchors on, so a rename
# must not silently stop the rewrite below from matching.
NPM_NAME = json.loads((REPO_ROOT / "nodejs/sdk/package.json").read_text())["name"]

# The Hub is deployed per tenant (one subdomain each), so there is no single
# base URL to hard-code. Publishing `servers` as a templated host variable makes
# the playground render an editable "host" field: readers type their own
# deployment and "Try it" targets it. A plain fixed URL would be wrong for every
# tenant but one. Re-applied on every run because `docs/openapi.json` is
# regenerated and the Hub itself emits a relative `{"url": "/"}`.
SERVERS = [
    {
        "url": "https://{host}",
        "variables": {
            "host": {
                "default": PUBLIC_BASE_URL.removeprefix("https://"),
                "description": "Hostname of your Neuland AI Hub deployment",
            }
        },
    }
]

# Package metadata the generator cannot set from the command line. The Python
# author email comes from the spec's `info.contact.email` (which the Hub does not
# set), and the Node `author` field is hardcoded in the generator template, so
# both are patched here after every regen. Change them in one place.
SDK_AUTHOR_NAME = "neuland.ai"
SDK_AUTHOR_EMAIL = "support@neuland.ai"
# License declaration. Until legal picks one, both manifests point at the LICENSE
# file (placeholder text). When decided, set SDK_LICENSE_SPDX = "MIT" (or
# "Apache-2.0") and both manifests switch to the SPDX form automatically.
SDK_LICENSE_SPDX: str | None = None
PY_PYPROJECT = REPO_ROOT / "python/sdk/pyproject.toml"
PY_SETUP = REPO_ROOT / "python/sdk/setup.py"
NODE_PACKAGE = REPO_ROOT / "nodejs/sdk/package.json"

# Injected at the top of the generated Query reference page on every run. The
# generated methods only take the resource name; the guide shows how to pass
# PostgREST filters. Lives here so it survives regeneration.
QUERY_NOTE = """<Note>
  These methods only take the resource name. Filters, column selection, sorting
  and embeds go in the query string. See
  [Read data with Query](/guides/query) for the pattern and ready-made recipes.
</Note>

"""

# One entry per generated SDK. `lang` selects the fenced-code language used when
# rewriting method-signature blockquotes.
SDKS = [
    {"src": "python/sdk/docs", "dest": "python", "tab": "Python SDK", "lang": "python"},
    {"src": "nodejs/sdk/docs", "dest": "node", "tab": "Node SDK", "lang": "typescript"},
]

# Curated "Get Started" group kept at the top of each SDK tab. Everything below
# it (the per-resource groups + Shared Models) is regenerated each run.
GET_STARTED_GROUP = "Get Started"
MODELS_SECTION = "Models"
SHARED_MODELS_GROUP = "Shared"

# The SSE streaming endpoints are intentionally excluded from the Hub's OpenAPI
# schema (`include_in_schema=False`), so a re-fetched `docs/openapi.json` won't
# contain them. We inject them here so they appear in the API Reference tab.
# They are consumed via the standalone streaming clients, NOT the generated SDK
# (`x-streaming: true` flags them so the coverage check ignores them).
_SSE_RESPONSE = {
    "200": {
        "description": "Server-Sent Events stream. Each frame is an SSE event; "
                       "the stream ends after a terminal `state` event.",
        "content": {"text/event-stream": {"schema": {"type": "string"}}},
    }
}
STREAMING_PATHS = {
    "/messages/stream": {
        "post": {
            "tags": ["Message"],
            "summary": "Stream Message",
            "description": "Create a message and stream its generation as "
                           "Server-Sent Events. Not part of the generated SDK — "
                           "use the standalone streaming client (see the "
                           "Streaming guide).",
            "operationId": "messages_stream_message",
            "x-streaming": True,
            "security": [{"APIKeyHeader": []}],
            "requestBody": {
                "required": True,
                "content": {"application/json": {"schema": {"$ref": "#/components/schemas/MessageIn"}}},
            },
            "responses": _SSE_RESPONSE,
        }
    },
    "/messages/{message_id}/stream": {
        "get": {
            "tags": ["Message"],
            "summary": "Observe Message Stream",
            "description": "Observe an existing message's generation as "
                           "Server-Sent Events. Not part of the generated SDK — "
                           "use the standalone streaming client (see the "
                           "Streaming guide).",
            "operationId": "messages_observe_message",
            "x-streaming": True,
            "security": [{"APIKeyHeader": []}],
            "parameters": [{
                "name": "message_id",
                "in": "path",
                "required": True,
                "schema": {"type": "integer", "title": "Message Id"},
            }],
            "responses": _SSE_RESPONSE,
        }
    },
}

# Markdown link with up to two levels of nested brackets in the text, e.g.
# `[**List[Optional[int]]**](int.md)` — so the link text is captured whole.
LINK_RE = re.compile(r"\[((?:[^\[\]]|\[(?:[^\[\]]|\[[^\]]*\])*\])*)\]\(([^)]+)\)")
CODE_SPAN_RE = re.compile(r"`[^`]*`")
LOCAL_MD_RE = re.compile(r"^([A-Za-z0-9_.]*)\.md(#.*)?$")
DOC_LINK_RE = re.compile(r"\]\(([A-Za-z0-9_]+)\.md")


# --------------------------------------------------------------------------- #
# Transform: generated markdown -> Mintlify-ready MDX
# --------------------------------------------------------------------------- #
def categorize(text: str) -> str:
    """An API/endpoint doc lists request URIs; everything else is a model."""
    return "endpoints" if "All URIs are relative" in text else "models"


def extract_title(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            title = line[2:].strip().strip("*").strip("`").strip()
            for prefix in ("neuland_hub_sdk.", "neuland-hub-sdk."):
                if title.startswith(prefix):
                    title = title[len(prefix):]
            return title or "Reference"
    return "Reference"


def _esc(segment: str) -> str:
    """Escape MDX-hostile characters in a non-code text segment."""
    return segment.replace("<", "&lt;").replace("{", "&#123;").replace("}", "&#125;")


def escape_outside_code(line: str) -> str:
    """Escape MDX-hostile chars, but leave inline code spans untouched."""
    out: list[str] = []
    pos = 0
    for m in CODE_SPAN_RE.finditer(line):
        out.append(_esc(line[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_esc(line[pos:]))
    return "".join(out)


def rewrite_links(line: str, dest: str, name_map: dict[str, str]) -> str:
    """Point generator-relative links at their new Mintlify locations.

    The generator sometimes emits broken targets for primitive types
    (`int.md`, `str.md`) or omits the target entirely (`.md`) for real models.
    For those, fall back to resolving by the link text, and if that fails too,
    drop the link wrapper and keep the plain text so no dead link survives.
    """

    def page_for(name: str) -> str | None:
        category = name_map.get(name)
        return f"/sdk/{dest}/reference/{category}/{name}" if category else None

    def repl(m: re.Match) -> str:
        text, target = m.group(1), m.group(2).strip()
        base = target.split("#", 1)[0]
        if base.endswith("README.md"):
            return f"[{text}](/sdk/{dest}/usage)"
        local = LOCAL_MD_RE.match(target)
        if not local:
            return m.group(0)
        name, anchor = local.group(1), (local.group(2) or "")
        url = page_for(name)
        if url:
            return f"[{text}]({url}{anchor})"
        url = page_for(text.strip("* `"))
        if url:
            return f"[{text}]({url})"
        return text  # primitive like int/str — keep the text, drop the dead link

    return LINK_RE.sub(repl, line)


def transform(text: str, dest: str, lang: str, name_map: dict[str, str]) -> str:
    text = text.replace("http://localhost", PUBLIC_BASE_URL)
    title = extract_title(text)

    body: list[str] = []
    in_fence = False
    seen_first_h1 = False
    sig_buf: list[str] = []  # consecutive "> ..." signature lines awaiting a fence

    def flush_signature() -> None:
        # Render the generator's blockquoted method signature as a code block so
        # it reads as code instead of a grey Mintlify callout.
        if not sig_buf:
            return
        body.append(f"```{lang}")
        body.extend(sig_buf)
        body.append("```")
        sig_buf.clear()

    for line in text.splitlines():
        stripped = line.lstrip()
        if stripped.startswith("```"):
            flush_signature()
            in_fence = not in_fence
            body.append(line)
            continue

        if in_fence:
            body.append(line)
            continue

        # Blockquoted signature line(s): buffer and emit as a fenced block.
        if line.startswith(">"):
            sig_buf.append(line.lstrip("> ").rstrip())
            continue
        flush_signature()

        if stripped.startswith("[[Back to"):
            continue
        if line.startswith("# "):
            if not seen_first_h1:
                seen_first_h1 = True
                continue
            line = "#" + line  # demote later H1s to H2 for a clean TOC
        line = rewrite_links(line, dest, name_map)
        line = escape_outside_code(line)
        body.append(line)

    flush_signature()
    safe_title = title.replace('"', '\\"')
    return f'---\ntitle: "{safe_title}"\n---\n\n' + "\n".join(body).strip() + "\n"


# --------------------------------------------------------------------------- #
# Resource mapping: model -> API tag, derived from the OpenAPI spec
# --------------------------------------------------------------------------- #
def _collect_refs(node, out: set[str]) -> None:
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str):
            out.add(ref.split("/")[-1])
        for v in node.values():
            _collect_refs(v, out)
    elif isinstance(node, list):
        for v in node:
            _collect_refs(v, out)


def build_model_to_tag() -> tuple[dict[str, str], list[str]]:
    """Map each component schema to its primary API tag, plus the tag order.

    A schema's primary tag is the first tag of the first operation that
    references it (directly or transitively). Schemas reached only via another
    schema inherit that schema's tag in a second pass.
    """
    spec = json.loads(OPENAPI.read_text(encoding="utf-8"))
    schemas = spec.get("components", {}).get("schemas", {})
    tag_order = [t.get("name") for t in spec.get("tags", []) if t.get("name")]

    def closure(name: str, seen: set[str]) -> None:
        if name in seen or name not in schemas:
            return
        seen.add(name)
        direct: set[str] = set()
        _collect_refs(schemas[name], direct)
        for r in direct:
            closure(r, seen)

    model_tag: dict[str, str] = {}
    for methods in spec.get("paths", {}).values():
        for op in methods.values():
            if not isinstance(op, dict) or "tags" not in op:
                continue
            primary = op["tags"][0]
            direct: set[str] = set()
            _collect_refs(op.get("parameters", []), direct)
            _collect_refs(op.get("requestBody", {}), direct)
            _collect_refs(op.get("responses", {}), direct)
            reached: set[str] = set()
            for d in direct:
                closure(d, reached)
            for s in reached:
                model_tag.setdefault(s, primary)

    # Second pass: schemas only reached via another schema inherit its tag.
    for _ in range(5):  # iterate so chains of references settle
        changed = False
        for owner, schema in schemas.items():
            owner_tag = model_tag.get(owner)
            if not owner_tag:
                continue
            refs = set()
            _collect_refs(schema, refs)
            for r in refs:
                if r not in model_tag:
                    model_tag[r] = owner_tag
                    changed = True
        if not changed:
            break

    return model_tag, tag_order


def propagate_via_doc_links(model_tag: dict[str, str], src_dir: Path) -> None:
    """Tag models the spec can't see by following the generated docs' own links.

    The generator synthesizes standalone model pages (e.g. `To`, `Cc`, `Bcc`)
    from inline schemas that never appear in `components.schemas`. Those pages
    are reachable only through another doc's links, so propagate tags across the
    doc-to-doc reference graph: an endpoint doc seeds its own tag, and any
    untagged model linked from a tagged doc inherits that tag. Iterates to a
    fixpoint so multi-hop chains (endpoint -> model -> sub-model) settle.
    """
    graph: dict[str, set[str]] = {}
    seed: dict[str, str] = dict(model_tag)
    for f in src_dir.glob("*.md"):
        text = f.read_text(encoding="utf-8")
        graph[f.stem] = set(DOC_LINK_RE.findall(text))
        if categorize(text) == "endpoints":
            seed.setdefault(f.stem, f.stem)  # an endpoint doc represents its own tag

    for _ in range(10):
        changed = False
        for owner, targets in graph.items():
            tag = seed.get(owner)
            if not tag:
                continue
            for m in targets:
                if m not in seed:
                    seed[m] = tag
                    changed = True
        if not changed:
            break

    for name, tag in seed.items():
        model_tag.setdefault(name, tag)


# --------------------------------------------------------------------------- #
# Sync + navigation
# --------------------------------------------------------------------------- #
def _inject_after_frontmatter(text: str, block: str) -> str:
    """Insert `block` right after the closing `---` of the MDX frontmatter."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            end = text.find("\n", end + 1) + 1
            return text[:end] + "\n" + block + text[end:].lstrip("\n")
    return block + text


def sync_sdk(sdk: dict) -> dict[str, list[str]]:
    src_dir = REPO_ROOT / sdk["src"]
    dest, lang = sdk["dest"], sdk["lang"]
    if not src_dir.is_dir():
        raise SystemExit(f"Generated SDK docs not found: {src_dir} (regenerate the SDK first)")

    md_files = sorted(src_dir.glob("*.md"))
    if not md_files:
        raise SystemExit(f"No markdown files in {src_dir}")

    name_map: dict[str, str] = {}
    contents: dict[Path, str] = {}
    for f in md_files:
        text = f.read_text(encoding="utf-8")
        contents[f] = text
        name_map[f.stem] = categorize(text)

    reference_dir = DOCS_ROOT / "sdk" / dest / "reference"
    if reference_dir.exists():
        shutil.rmtree(reference_dir)

    pages: dict[str, list[str]] = {"endpoints": [], "models": []}
    for f in md_files:
        category = name_map[f.stem]
        out_dir = reference_dir / category
        out_dir.mkdir(parents=True, exist_ok=True)
        out_text = transform(contents[f], dest, lang, name_map)
        if category == "endpoints" and f.stem == "Query":
            out_text = _inject_after_frontmatter(out_text, QUERY_NOTE)
        (out_dir / f"{f.stem}.mdx").write_text(out_text, encoding="utf-8")
        pages[category].append(f.stem)

    pages["endpoints"].sort()
    pages["models"].sort()
    return pages


def build_resource_groups(dest: str, pages: dict[str, list[str]],
                          model_tag: dict[str, str], tag_order: list[str]) -> list:
    """Build the SDK tab's navigation items (excluding the Get Started group).

    Layout: the per-resource method pages are listed flat (no individual group
    headers), followed by a single "Models" group whose pages are nested
    sub-groups — one per resource, in the same tag order. Models the spec maps
    to no resource fall into a "Shared" sub-group under Models.
    """
    endpoints = pages["endpoints"]
    models = pages["models"]
    endpoint_set = set(endpoints)

    def page(category: str, stem: str) -> str:
        return f"sdk/{dest}/reference/{category}/{stem}"

    # Resolve a tag to the endpoint doc (resource) that represents it. Most tags
    # match a doc name directly; a versioned tag like "Sharepoint v1" collapses
    # onto its base resource. Tags without any endpoint doc -> Shared.
    def resource_for_tag(tag: str | None) -> str | None:
        if not tag:
            return None
        if tag in endpoint_set:
            return tag
        compact = tag.replace(" ", "")
        for ep in endpoints:
            if compact.lower().startswith(ep.lower()) or ep.lower() == compact.lower():
                return ep
        return None

    models_by_resource: dict[str, list[str]] = {}
    shared: list[str] = []
    for m in models:
        resource = resource_for_tag(model_tag.get(m))
        if resource:
            models_by_resource.setdefault(resource, []).append(m)
        else:
            shared.append(m)

    # Order resources by the spec's tag order; leftover docs (e.g. "Default") last.
    def tag_index(ep: str) -> int:
        for i, t in enumerate(tag_order):
            if resource_for_tag(t) == ep:
                return i
        return len(tag_order)

    ordered = sorted(endpoints, key=lambda ep: (tag_index(ep), ep))

    # Method pages listed flat, in tag order — no per-resource group headers.
    method_pages = [page("endpoints", ep) for ep in ordered]

    # Separate Models section: a sub-group per resource that has models.
    model_subgroups: list[dict] = []
    for ep in ordered:
        ms = models_by_resource.get(ep)
        if ms:
            model_subgroups.append({"group": ep, "pages": [page("models", m) for m in sorted(ms)]})
    if shared:
        model_subgroups.append({"group": SHARED_MODELS_GROUP,
                                "pages": [page("models", m) for m in sorted(shared)]})

    models_section = [{"group": MODELS_SECTION, "pages": model_subgroups}] if model_subgroups else []
    return method_pages + models_section


def _page_exists(ref: str) -> bool:
    return (DOCS_ROOT / (ref + ".mdx")).exists() or (DOCS_ROOT / (ref + ".md")).exists()


def _existing_guide_pages() -> list[str]:
    d = DOCS_ROOT / "guides"
    return [f"guides/{p.stem}" for p in sorted(d.glob("*.mdx"))] if d.is_dir() else []


def _default_get_started(dest: str) -> dict:
    pages = [f"sdk/{dest}/{n}" for n in ("installation", "usage", "streaming")
             if _page_exists(f"sdk/{dest}/{n}")]
    return {"group": GET_STARTED_GROUP, "pages": pages}


def _all_refs(container: dict) -> list[str]:
    refs: list[str] = []
    def walk(pages):
        for p in pages:
            walk(p.get("pages", [])) if isinstance(p, dict) else refs.append(p)
    for g in container.get("groups", []):
        walk(g.get("pages", []))
    walk(container.get("pages", []))
    return refs


def update_navigation(groups_by_tab: dict[str, list]) -> None:
    """Rebuild the SDK tabs, and self-heal the overall tab structure.

    The Mintlify web editor can revert `docs.json` to older states, dropping the
    SDK tabs or breaking the Guides links. To make `openapi.json` + this script
    enough to regenerate everything, we CREATE any missing tab (SDK tabs, API
    Reference) and repair the Guides tab when its pages no longer resolve.
    """
    config = json.loads(DOCS_JSON.read_text(encoding="utf-8"))
    tabs = config.setdefault("navigation", {}).setdefault("tabs", [])

    def find(name: str):
        return next((t for t in tabs if t.get("tab") == name), None)

    # Guides tab: create a skeleton if missing, or repair it if its links broke.
    guide_pages = _existing_guide_pages()
    guides_tab = find("Guides")
    has_guide_tab = guides_tab or find("User Guide") or find("Integration Guide")
    if guides_tab is None and not has_guide_tab and guide_pages:
        tabs.insert(0, {"tab": "Guides",
                        "groups": [{"group": "Getting Started", "pages": guide_pages}]})
    elif guides_tab is not None and guide_pages:
        refs = _all_refs(guides_tab)
        if refs and any(not _page_exists(r) for r in refs):
            guides_tab.pop("pages", None)
            guides_tab["groups"] = [{"group": "Getting Started", "pages": guide_pages}]
            print("  repaired broken 'Guides' tab links")

    # SDK tabs: create if missing, keep the curated Get Started group, then fill
    # with the generated method pages + Models section.
    for sdk in SDKS:
        tab = find(sdk["tab"])
        if tab is None:
            tab = {"tab": sdk["tab"]}
            tabs.append(tab)
            print(f"  created missing '{sdk['tab']}' tab")
        existing = list(tab.get("groups", [])) + [
            p for p in tab.get("pages", []) if isinstance(p, dict)
        ]
        get_started = [g for g in existing if g.get("group") == GET_STARTED_GROUP]
        if not get_started:
            get_started = [_default_get_started(sdk["dest"])]
        tab.pop("groups", None)
        tab["pages"] = get_started + groups_by_tab[sdk["tab"]]

    # API Reference tab: create if missing (it just points at the spec).
    if find("API Reference") is None:
        tabs.append({"tab": "API Reference", "openapi": "openapi.json"})
        print("  created missing 'API Reference' tab")

    DOCS_JSON.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
    print(f"  updated navigation in {DOCS_JSON.relative_to(REPO_ROOT)}")


SDK_METHOD_RE = re.compile(r"^# \*\*([A-Za-z0-9_]+)\*\*", re.M)


def verify_coverage(src_dir: Path) -> None:
    """Warn if the generated SDK is out of sync with the API Reference spec.

    The API Reference tab renders `docs/openapi.json` directly, while the SDK
    pages come from the committed (generated) SDK. If the SDK was generated from
    an older spec, the two drift: endpoints exist in the API Reference with no
    SDK method. This compares the spec's operationIds to the SDK's method docs
    and reports the gap so it can be fixed by regenerating the SDK.
    """
    spec = json.loads(OPENAPI.read_text(encoding="utf-8"))
    spec_ops: dict[str, str] = {}  # operationId -> primary tag
    for methods in spec.get("paths", {}).values():
        for verb, op in methods.items():
            if verb.lower() in ("get", "post", "put", "patch", "delete") and isinstance(op, dict):
                # Streaming endpoints are intentionally not in the SDK — skip them.
                if op.get("operationId") and not op.get("x-streaming"):
                    spec_ops[op["operationId"]] = (op.get("tags") or ["(untagged)"])[0]

    sdk_methods: set[str] = set()
    for f in src_dir.glob("*.md"):
        text = f.read_text(encoding="utf-8")
        if "All URIs are relative" in text:
            sdk_methods.update(SDK_METHOD_RE.findall(text))

    missing = sorted(set(spec_ops) - sdk_methods)
    print(f"Coverage: {len(spec_ops)} spec operations, {len(sdk_methods)} SDK methods.")
    if not missing:
        print("  ✓ every API Reference operation has an SDK method.")
        return

    missing_tags = sorted({spec_ops[o] for o in missing})
    print(f"  ⚠ {len(missing)} operation(s) in openapi.json are NOT in the SDK "
          f"(SDK looks stale). Affected resources: {', '.join(missing_tags)}")
    print("    Regenerate the SDKs from the current spec (see MAINTAINING.md), "
          "then re-run this script.")


def ensure_servers() -> None:
    """Force `docs/openapi.json`'s `servers` to the editable host variable.

    The Hub emits a relative `{"url": "/"}` and a static export writes whatever
    `--server` was passed, so neither produces the templated form the playground
    needs. Idempotent: rewrites only when the block differs.
    """
    spec = json.loads(OPENAPI.read_text(encoding="utf-8"))
    if spec.get("servers") == SERVERS:
        print("  servers block already correct in openapi.json")
        return
    spec["servers"] = SERVERS
    OPENAPI.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    print(f"  set servers to editable host variable "
          f"(default: {SERVERS[0]['variables']['host']['default']})")


def merge_streaming_endpoints() -> None:
    """Inject the SSE streaming endpoints into `docs/openapi.json` if absent.

    The Hub hides these routes from its schema, so a re-fetched spec drops them.
    Re-injecting on every run keeps them in the API Reference tab regardless.
    """
    spec = json.loads(OPENAPI.read_text(encoding="utf-8"))
    paths = spec.setdefault("paths", {})
    added = [p for p in STREAMING_PATHS if p not in paths]
    if not added:
        print("  streaming endpoints already present in openapi.json")
        return
    for p in added:
        paths[p] = STREAMING_PATHS[p]
    OPENAPI.write_text(json.dumps(spec, indent=2) + "\n", encoding="utf-8")
    print(f"  injected streaming endpoints into openapi.json: {', '.join(added)}")


def fix_sdk_metadata() -> None:
    """Patch the package metadata the generator leaves at its defaults.

    Idempotent: rewrites the author name/email in `pyproject.toml` and
    `setup.py`, and the `author` field in the Node `package.json`. Everything
    the generator *can* set (repo URL, version, package URL) is passed on the
    command line in MAINTAINING.md instead, so it is not touched here.
    """
    changed: list[str] = []

    text = PY_PYPROJECT.read_text()
    new = re.sub(r'\{name = "[^"]*",\s*email = "[^"]*"\}',
                 f'{{name = "{SDK_AUTHOR_NAME}",email = "{SDK_AUTHOR_EMAIL}"}}', text, count=1)
    if new != text:
        PY_PYPROJECT.write_text(new); changed.append(PY_PYPROJECT.name)

    text = PY_SETUP.read_text()
    new = re.sub(r'^(\s*)author="[^"]*",', rf'\1author="{SDK_AUTHOR_NAME}",', text, count=1, flags=re.M)
    new = re.sub(r'^(\s*)author_email="[^"]*",', rf'\1author_email="{SDK_AUTHOR_EMAIL}",', new, count=1, flags=re.M)
    if new != text:
        PY_SETUP.write_text(new); changed.append(PY_SETUP.name)

    # Both SDK READMEs ship to the registries, where their relative `docs/*.md`
    # links are dead (the docs folder is not in the wheel; npm does not serve
    # it). Point them at the GitHub copies instead.
    for readme, sub in ((REPO_ROOT / "python/sdk/README.md", "python/sdk"),
                        (REPO_ROOT / "nodejs/sdk/README.md", "nodejs/sdk")):
        text = readme.read_text()
        new = re.sub(r"\]\((?:\./)?docs/([A-Za-z0-9_.-]+\.md(?:#[A-Za-z0-9_-]*)?)\)",
                     rf"](https://github.com/neulandAI/neuland-ai-hub-sdk-sample/blob/dev/{sub}/docs/\1)", text)
        if new != text:
            readme.write_text(new)
            if readme.name not in changed: changed.append(f"{sub}/README.md")

    # Both SDK READMEs: replace the spec's misleading auth paragraph (bearer
    # token) with the API-key truth plus a docs-site link, drop generator
    # boilerplate sections, and fix the localhost base-URL line. The Hub's
    # info.description is the source of the paragraph; until it is fixed
    # upstream this keeps the registry pages honest.
    AUTH_OLD = ("Most endpoints require authentication. Obtain a token via the **Auth**\n"
                "endpoints (or use an **ApiKey**) and send it as a bearer token in the\n"
                "`Authorization` header.")
    AUTH_NEW = ("Every request is authenticated with an **API key** sent in the `X-API-KEY`\n"
                "header. Create one in the Hub under **Settings → API Keys**. API methods take\n"
                "an object's `public_id` (a UUID), never its integer `id`.\n\n"
                f"Full guides, quickstart and API reference: {DOCS_URL}")
    NODE_INTRO = (f"## {NPM_NAME}@")
    NODE_INTRO_NEW = ("TypeScript/JavaScript client for the **Neuland AI Hub API**: chat, "
                      "retrieval-augmented document Q&A, assistants, and the surrounding "
                      "workspace and integration features.\n\n" + AUTH_NEW.split("\n\n", 1)[0] + "\n\n"
                      f"Full guides, quickstart and API reference: {DOCS_URL}\n\n## {NPM_NAME}@")
    for readme in (REPO_ROOT / "python/sdk/README.md", REPO_ROOT / "nodejs/sdk/README.md"):
        text = readme.read_text(); new = text
        new = new.replace(AUTH_OLD, AUTH_NEW)
        # Upgrade the paragraph from earlier releases, where this sentence was shorter.
        new = new.replace("header. Create one in the Hub under **Settings → API Keys**.\n\n",
                          "header. Create one in the Hub under **Settings → API Keys**. API methods take\n"
                          "an object's `public_id` (a UUID), never its integer `id`.\n\n")
        if readme.parent.parent.name == "nodejs" and DOCS_URL not in new:
            new = new.replace(NODE_INTRO, NODE_INTRO_NEW, 1)
        new = new.replace("All URIs are relative to *http://localhost*", f"All URIs are relative to *{PUBLIC_BASE_URL}*")
        # python: obsolete setuptools + pytest sections
        new = re.sub(r"### Setuptools\n\nInstall via \[Setuptools\].*?(?=## Getting Started)", "", new, flags=re.S)
        new = re.sub(r"### Tests\n\nExecute `pytest` to run the tests\.\n\n", "", new)
        # node: generator's publish/unpublished instructions
        new = re.sub(r"### Publishing\n\nFirst build the package then run `npm publish`\n\n", "", new)
        new = re.sub(r"_unPublished \(not recommended\):_\n\n```\nnpm install PATH_TO_GENERATED_PACKAGE --save\n```\n", "", new)
        if new != text:
            readme.write_text(new)
            key = f"{readme.parent.parent.name}/{readme.parent.name}/README.md"
            if key not in changed: changed.append(key)

    # The generated Python README ships to PyPI: replace the generator's git-URL
    # install snippet with the registry install.
    readme = REPO_ROOT / "python/sdk/README.md"
    text = readme.read_text()
    new = re.sub(r"If the python package is hosted on a repository, you can install directly using:\n\n```sh\npip install [^\n]+\n```\n\(you may need to run `pip` with root permission: `sudo pip install [^`]+`\)",
                 "```sh\npip install neuland-hub-sdk\n```", text, count=1)
    if new != text:
        readme.write_text(new); changed.append(readme.name)

    # pyproject: license line right after requires-python (generator emits none)
    text = PY_PYPROJECT.read_text()
    py_license = f'license = "{SDK_LICENSE_SPDX}"' if SDK_LICENSE_SPDX else 'license = {file = "LICENSE"}'
    new = re.sub(r'^license = .*\n', '', text, flags=re.M)
    new = re.sub(r'^(requires-python = .*\n)', lambda m: m.group(1) + py_license + "\n", new, count=1, flags=re.M)
    if new != text:
        PY_PYPROJECT.write_text(new)
        if PY_PYPROJECT.name not in changed: changed.append(PY_PYPROJECT.name)

    pkg = json.loads(NODE_PACKAGE.read_text())
    node_license = SDK_LICENSE_SPDX or "SEE LICENSE IN LICENSE"
    if pkg.get("author") != SDK_AUTHOR_NAME or pkg.get("license") != node_license:
        pkg["author"] = SDK_AUTHOR_NAME
        pkg["license"] = node_license
        NODE_PACKAGE.write_text(json.dumps(pkg, indent=2) + "\n"); changed.append(NODE_PACKAGE.name)

    # package-lock.json mirrors name/version/license in its root entry; keep it
    # in step so `npm ci` and `npm pack` report the same metadata.
    lock_path = NODE_PACKAGE.with_name("package-lock.json")
    if lock_path.exists():
        lock = json.loads(lock_path.read_text())
        root = lock.get("packages", {}).get("", {})
        wanted = {"version": pkg["version"], "license": pkg["license"]}
        if any(root.get(k) != v for k, v in wanted.items()) or lock.get("version") != pkg["version"]:
            root.update(wanted); lock["version"] = pkg["version"]
            lock_path.write_text(json.dumps(lock, indent=2) + "\n"); changed.append(lock_path.name)

    print("  fixed SDK metadata in: " + (", ".join(changed) if changed else "(nothing to change)"))


def fix_python_sdk_code() -> None:
    """Patch two generator defects in the generated Python SDK runtime (this repo).

    1. rest.py sends form-urlencoded and multipart bodies through
       ``pool_manager.request()``. urllib3 treats DELETE as a body-less method
       there and rejects the ``encode_multipart`` argument, so every DELETE with
       a form body raises TypeError. ``request_encode_body()`` accepts the same
       arguments for any HTTP method.
    2. api_client.py's deserializer cannot resolve response types wrapped in
       ``Optional[...]`` (the generator emits ``List[Optional[str]]`` for plain
       string arrays) and raises AttributeError on a successful response.
       Unwrap the Optional before resolving the inner type.
    Idempotent; reapplied after every regeneration.
    """
    changed: list[str] = []
    rest = REPO_ROOT / "python/sdk/neuland_hub_sdk/rest.py"
    text = rest.read_text(encoding="utf-8")
    new = re.sub(r"self\.pool_manager\.request\((\s+method,\s+url,\s+fields=post_params,)",
                 r"self.pool_manager.request_encode_body(\1", text)
    if new != text:
        rest.write_text(new, encoding="utf-8"); changed.append(rest.name)

    client = REPO_ROOT / "python/sdk/neuland_hub_sdk/api_client.py"
    text = client.read_text(encoding="utf-8")
    anchor = "        if isinstance(klass, str):\n            if klass.startswith('List['):"
    patch = ("        if isinstance(klass, str):\n"
             "            if klass.startswith('Optional['):\n"
             "                klass = klass[len('Optional['):-1]\n"
             "            if klass.startswith('List['):")
    if anchor in text and patch not in text:
        client.write_text(text.replace(anchor, patch, 1), encoding="utf-8"); changed.append(client.name)

    # 3. urllib3 strips only Authorization, Cookie and Proxy-Authorization when a
    #    redirect leaves the host, so X-API-KEY followed it. Give the pool a Retry
    #    that also strips the SDK's credential headers. A user-supplied
    #    `configuration.retries` (int or Retry) is kept and extended.
    text = rest.read_text(encoding="utf-8")
    anchor = ("        if configuration.retries is not None:\n"
              "            pool_args['retries'] = configuration.retries\n")
    patch = ("        # Never forward credentials to another host on a redirect.\n"
             "        retries = urllib3.util.Retry.from_int(configuration.retries)\n"
             "        pool_args['retries'] = retries.new(remove_headers_on_redirect=(\n"
             "            set(retries.remove_headers_on_redirect) | SENSITIVE_HEADERS))\n")
    const = ('\n# Credential headers stripped when a redirect points to another host.\n'
             'SENSITIVE_HEADERS = {"x-api-key", "x-entra-access-token", "authorization", "cookie"}\n')
    if anchor in text:
        text = text.replace(anchor, patch, 1)
        imp = "from neuland_hub_sdk.exceptions import ApiException, ApiValueError\n"
        text = text.replace(imp, imp + const, 1)
        rest.write_text(text, encoding="utf-8")
        if rest.name not in changed:
            changed.append(rest.name)
    print("  patched python SDK runtime: " + (", ".join(changed) if changed else "(already patched)"))
    fix_python_from_dict()


FROM_DICT_RE = re.compile(
    r"(        _obj = cls\.model_validate\(\{\n)(.*?)(\n        \}\))", re.S)


def fix_python_from_dict() -> None:
    """Make generated ``Model.from_dict`` keep only the keys the caller passed.

    The generator builds every field with ``obj.get(...)``, so a missing key
    becomes an explicit ``None``. ``to_dict()`` then sends it as ``null`` because
    it was "set", and a PATCH built with ``from_dict({"name": ...})`` nulled every
    other field (the Hub answered 500). Absent optional keys now fall back to the
    model default and stay out of the request body; required keys keep the old
    behaviour (missing -> None) so response parsing is unchanged. Idempotent.
    """
    count = 0
    for path in sorted((REPO_ROOT / "python/sdk/neuland_hub_sdk/models").glob("*.py")):
        text = path.read_text(encoding="utf-8")
        new = FROM_DICT_RE.sub(
            lambda m: ("        _obj = cls.model_validate({k: v for _keep in [set(obj) | {f.alias or n for n, f in cls.model_fields.items() if f.is_required()}] for k, v in {\n"
                       + m.group(2) + "\n        }.items() if k in _keep})"), text)
        if new != text:
            path.write_text(new, encoding="utf-8")
            count += 1
    print(f"  patched python from_dict: {count} model(s)")


NODE_REQUEST_ANCHOR = """        const axiosRequestArgs = {...axiosArgs.options, url: (axios.defaults.baseURL ? '' : configuration?.basePath ?? basePath) + axiosArgs.url};
        return axios.request<T, R>(axiosRequestArgs);"""

NODE_REQUEST_PATCH = """        const axiosRequestArgs: RawAxiosRequestConfig = {...axiosArgs.options, url: (axios.defaults.baseURL ? '' : configuration?.basePath ?? basePath) + axiosArgs.url};
        guardRedirects(axiosRequestArgs, axios.defaults.baseURL);
        return axios.request<T, R>(axiosRequestArgs).catch((error: unknown) => { throw redactError(error); });"""

NODE_HELPERS = """
/** Credential headers the SDK must never forward to another host or print. */
const SENSITIVE_HEADERS = ['x-api-key', 'x-entra-access-token', 'authorization', 'cookie', 'proxy-authorization'];

/**
 * axios (follow-redirects) strips only Authorization and Cookie when a redirect
 * leaves the host. Strip X-API-KEY and the other credential headers as well.
 */
function guardRedirects(args: RawAxiosRequestConfig, baseURL?: string) {
    let origin: string | undefined;
    try { origin = new URL(args.url ?? '', baseURL).host; } catch { return; }
    const userHook = (args as any).beforeRedirect;
    (args as any).beforeRedirect = (options: any, responseDetails: any) => {
        const target = options.host ?? options.hostname;
        if (target && target !== origin && options.headers) {
            for (const name of Object.keys(options.headers)) {
                if (SENSITIVE_HEADERS.includes(name.toLowerCase())) delete options.headers[name];
            }
        }
        if (typeof userHook === 'function') userHook(options, responseDetails);
    };
}

function redactHeaders(headers: any) {
    if (!headers || typeof headers !== 'object') return;
    for (const name of Object.keys(headers)) {
        if (SENSITIVE_HEADERS.includes(name.toLowerCase())) headers[name] = '[REDACTED]';
    }
}

/**
 * An axios error carries the request config (headers included) and the raw
 * Node request, so printing it showed the API key many times. Redact the
 * headers and hide the raw request objects from console output.
 */
function redactError(error: unknown): unknown {
    const err = error as any;
    if (!err || typeof err !== 'object' || !err.isAxiosError) return error;
    redactHeaders(err.config?.headers);
    redactHeaders(err.response?.config?.headers);
    for (const holder of [err, err.response]) {
        if (holder && 'request' in holder) {
            Object.defineProperty(holder, 'request', { value: holder.request, enumerable: false, configurable: true, writable: true });
        }
    }
    return err;
}
"""


def fix_node_sdk_code() -> None:
    """Patch the generated Node SDK's request function (common.ts).

    Adds redirect credential stripping and API-key redaction on axios errors;
    see NODE_HELPERS. Idempotent; reapplied after every regeneration. Rebuild
    the Node SDK (`npm run build`) after running this script.
    """
    common = REPO_ROOT / "nodejs/sdk/common.ts"
    text = common.read_text(encoding="utf-8")
    if "function redactError" in text:
        print("  patched node SDK runtime: (already patched)")
        return
    if NODE_REQUEST_ANCHOR not in text:
        sys.exit("common.ts: createRequestFunction changed shape; update NODE_REQUEST_ANCHOR")
    text = text.replace(NODE_REQUEST_ANCHOR, NODE_REQUEST_PATCH, 1)
    text = text.replace("import type { AxiosInstance, AxiosResponse } from 'axios';",
                        "import type { AxiosInstance, AxiosResponse, RawAxiosRequestConfig } from 'axios';", 1)
    marker = "export const createRequestFunction"
    text = text.replace(marker, NODE_HELPERS.lstrip("\n") + "\n" + marker, 1)
    common.write_text(text, encoding="utf-8")
    print("  patched node SDK runtime: common.ts")


def fix_python_examples() -> None:
    """Make the generated Python examples runnable, in place, before they are synced.

    The generator writes `api_instance = neuland_hub_sdk.Chat(api_client)`. With
    the short class names (apiNameSuffix=), 13 API classes share a name with a
    data model and the model wins at package level, so that line raises
    TypeError. Rewrite every example to the module-import form the sample app
    uses, which always works. Also add the `import os` the examples rely on and
    drop the OAuth lines: the SDK's only auth scheme is the X-API-KEY header.
    Idempotent. Applies to python/sdk/docs/*.md and python/sdk/README.md; the
    Mintlify copies are produced from those files afterwards.
    """
    api_dir = REPO_ROOT / "python/sdk/neuland_hub_sdk/api"
    class_module: dict[str, str] = {}
    for f in api_dir.glob("*.py"):
        m = re.search(r"^class ([A-Za-z0-9_]+)\s*[:(]", f.read_text(encoding="utf-8"), re.M)
        if m:
            class_module[m.group(1)] = f.stem
    call_re = re.compile(r"neuland_hub_sdk\.([A-Z][A-Za-z0-9_]*)\(api_client\)")
    block_re = re.compile(r"```python\n(.*?)```", re.S)

    def fix_block(code: str) -> str:
        names = {n for n in call_re.findall(code) if n in class_module}
        if names:
            code = call_re.sub(lambda m: f"{m.group(1)}(api_client)" if m.group(1) in class_module else m.group(0), code)
            imports = "".join(f"from neuland_hub_sdk.api.{class_module[n]} import {n}\n" for n in sorted(names))
            code = code.replace("import neuland_hub_sdk\n", "import neuland_hub_sdk\n" + imports, 1)
        # Names the generated examples use without importing them.
        for pat, imp in (
            (r"\bos\.environ", "import os"),
            (r"\bUUID\(", "from uuid import UUID"),
            (r"\bdatetime\.", "import datetime"),
            (r"\bdate\(", "from datetime import date"),
            (r"\bDecimal\(", "from decimal import Decimal"),
        ):
            if re.search(pat, code) and not re.search("^" + re.escape(imp) + "$", code, re.M):
                code = imp + "\n" + code
        lines = [ln for ln in code.split("\n")
                 if 'configuration.access_token = os.environ["ACCESS_TOKEN"]' not in ln]
        code = "\n".join(lines)
        # The generator hard-codes its own default host into every example.
        code = code.replace('host = "http://localhost"', f'host = "{PUBLIC_BASE_URL}"')
        code = code.replace("# Defining the host is optional and defaults to http://localhost",
                            "# Your Hub API URL")
        return code

    changed = 0
    # Every generated page states the generator's default base URL.
    for path in list((REPO_ROOT / "python/sdk/docs").glob("*.md")) + list((REPO_ROOT / "nodejs/sdk/docs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        new = text.replace("All URIs are relative to *http://localhost*", f"All URIs are relative to *{PUBLIC_BASE_URL}*")
        if new != text:
            path.write_text(new, encoding="utf-8"); changed += 1
    targets = list((REPO_ROOT / "python/sdk/docs").glob("*.md")) + [REPO_ROOT / "python/sdk/README.md"]
    for path in targets:
        text = path.read_text(encoding="utf-8")
        new = block_re.sub(lambda m: "```python\n" + fix_block(m.group(1)) + "```", text)
        new = new.replace("* OAuth Authentication (OAuth2PasswordBearer):\n", "")
        if new != text:
            path.write_text(new, encoding="utf-8"); changed += 1
    print(f"  fixed python examples in {changed} generated file(s)" if changed else "  python examples already fixed")


NODE_CLASS_RE = re.compile(r"^export class (\w+) extends BaseAPI \{\n(.*?)^\}\n", re.M | re.S)
NODE_METHOD_RE = re.compile(
    r"^    public (\w+)\((?:(requestParameters: (\w+)(?: = \{\})?), )?options\?: RawAxiosRequestConfig\)", re.M)
NODE_IFACE_RE = re.compile(r"^export interface (\w+) \{\n(.*?)^\}\n", re.M | re.S)
NODE_FIELD_RE = re.compile(r"^    readonly (\w+)\??:", re.M)
NODE_SECTION_RE = re.compile(r"^# \*\*(\w+)\*\*\n", re.M)
NODE_SIG_RE = re.compile(r"\A> (.*?)\b(\w+)\(([^()\n]*)\)\n")
NODE_CALL_RE = re.compile(r"apiInstance\.(\w+)\(\n((?:    \w+,?\n)+)\);")
NODE_PARAMS_HEAD = "### Parameters\n\n|Name | Type |"
NODE_PARAMS_NOTE = "Pass these as properties of one request object (`{iface}`).\n\n"


def node_request_shapes() -> dict[str, dict[str, tuple[str, str, list[str]] | None]]:
    """Read the real Node method signatures from the generated `api.ts`.

    Returns `{ApiClass: {method: (parameter, RequestInterface, [fields]) | None}}`,
    where `parameter` is the first parameter exactly as declared and `None`
    marks a method that takes no request object.
    """
    api = (REPO_ROOT / "nodejs/sdk/api.ts").read_text(encoding="utf-8")
    fields = {m.group(1): NODE_FIELD_RE.findall(m.group(2)) for m in NODE_IFACE_RE.finditer(api)}
    shapes: dict[str, dict[str, tuple[str, str, list[str]] | None]] = {}
    for cls in NODE_CLASS_RE.finditer(api):
        methods = shapes.setdefault(cls.group(1), {})
        for m in NODE_METHOD_RE.finditer(cls.group(2)):
            name, param, iface = m.groups()
            if iface is None:
                methods[name] = None
            elif iface not in fields:
                sys.exit(f"api.ts: {cls.group(1)}.{name} takes {iface}, which is not declared")
            else:
                methods[name] = (param, iface, fields[iface])
    return shapes


def fix_node_examples() -> None:
    """Show the single-request-object call style in the generated Node docs.

    The Node SDK is generated with `useSingleRequestParameter=true`, so every
    method takes one named object: `auth.authLogin({ username, password })`.
    The generator's docs template ignores that option and still prints the
    positional form (`method(\n    a,\n    b\n)`), which no longer compiles.
    For each method section in nodejs/sdk/docs/*.md this rewrites, in place:

    - the example call, to `method({\n    a,\n    b\n})` (shorthand properties);
    - the signature line under the heading, to the parameter declared in
      `api.ts` (`> Out method(requestParameters: XxxRequest)`);
    - the Parameters table, which gets a line naming the request object.

    Every name is checked against the method's `*Request` interface in
    `api.ts`; the script stops if a method or a property does not exist there,
    rather than publish an example that cannot work. Methods without parameters
    stay `method()`. Idempotent. The Mintlify copies are produced from these
    files afterwards.
    """
    shapes = node_request_shapes()
    if not any(shapes.values()):
        sys.exit("api.ts: no API methods found; update NODE_CLASS_RE / NODE_METHOD_RE")
    if not any(spec for methods in shapes.values() for spec in methods.values()):
        sys.exit("api.ts: no method takes a request object; was the Node SDK generated "
                 "without useSingleRequestParameter=true? (see MAINTAINING.md)")

    changed = sections = 0
    for path in sorted((REPO_ROOT / "nodejs/sdk/docs").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if categorize(text) != "endpoints":
            continue
        methods = shapes.get(path.stem)
        if methods is None:
            sys.exit(f"{path.name}: no API class named {path.stem} in api.ts")
        # parts = [preamble, method, body, method, body, ...]
        parts = NODE_SECTION_RE.split(text)
        out = [parts[0]]
        for name, body in zip(parts[1::2], parts[2::2]):
            if name not in methods:
                sys.exit(f"{path.name}: {path.stem}.{name} is documented but not in api.ts")
            spec = methods[name]
            sections += 1

            def sig(m: re.Match, name=name, spec=spec) -> str:
                if m.group(2) != name:
                    sys.exit(f"{path.name}: signature line under {name} names {m.group(2)}")
                return f"> {m.group(1)}{name}({spec[0] if spec else ''})\n"

            body, n = NODE_SIG_RE.subn(sig, body, count=1)
            if n != 1:
                sys.exit(f"{path.name}: no signature line under {name}; update NODE_SIG_RE")

            def call(m: re.Match, name=name, spec=spec) -> str:
                args = [a.strip().rstrip(",") for a in m.group(2).splitlines()]
                if m.group(1) != name or spec is None:
                    sys.exit(f"{path.name}: example under {name} calls {m.group(1)} with arguments")
                unknown = [a for a in args if a not in spec[2]]
                if unknown:
                    sys.exit(f"{path.name}: {name} example passes {', '.join(unknown)}, "
                             f"not in {spec[1]}")
                return f"apiInstance.{name}({{\n{m.group(2)}}});"

            body = NODE_CALL_RE.sub(call, body)
            if spec:
                if f"apiInstance.{name}({{\n" not in body:
                    sys.exit(f"{path.name}: no example call found under {name}; update NODE_CALL_RE")
                note = NODE_PARAMS_NOTE.format(iface=spec[1])
                if NODE_PARAMS_HEAD in body and note not in body:
                    body = body.replace(NODE_PARAMS_HEAD,
                                        "### Parameters\n\n" + note + "|Name | Type |", 1)
            elif f"apiInstance.{name}();" not in body:
                sys.exit(f"{path.name}: {name} takes no parameters but its example passes some")
            out += [f"# **{name}**\n", body]
        undocumented = sorted(set(methods) - set(parts[1::2]))
        if undocumented:
            sys.exit(f"{path.name}: in api.ts but not documented: {', '.join(undocumented)}")
        new = "".join(out)
        if new != text:
            path.write_text(new, encoding="utf-8"); changed += 1
    readme = (REPO_ROOT / "nodejs/sdk/README.md").read_text(encoding="utf-8")
    if NODE_CALL_RE.search(readme):
        sys.exit("nodejs/sdk/README.md now has a positional example call; extend fix_node_examples")
    print(f"  node examples: {sections} method sections checked against api.ts, "
          + (f"rewrote {changed} generated file(s)" if changed else "already in request-object form"))


def main() -> None:
    print("Syncing generated SDK docs into the Mintlify tree...")
    fix_sdk_metadata()
    fix_python_sdk_code()
    fix_node_sdk_code()
    fix_python_examples()
    fix_node_examples()
    ensure_servers()
    merge_streaming_endpoints()
    model_tag, tag_order = build_model_to_tag()
    # Both SDKs share the same spec/model names, so derive the link graph once.
    propagate_via_doc_links(model_tag, REPO_ROOT / SDKS[0]["src"])
    groups_by_tab: dict[str, list] = {}
    for sdk in SDKS:
        pages = sync_sdk(sdk)
        items = build_resource_groups(sdk["dest"], pages, model_tag, tag_order)
        groups_by_tab[sdk["tab"]] = items
        models_group = next((i for i in items if isinstance(i, dict)
                             and i["group"] == MODELS_SECTION), None)
        subgroups = len(models_group["pages"]) if models_group else 0
        print(f"  {sdk['dest']}: {len(pages['endpoints'])} method pages, "
              f"{len(pages['models'])} models in {subgroups} resource sub-groups")
    update_navigation(groups_by_tab)
    verify_coverage(REPO_ROOT / SDKS[0]["src"])
    print("Done.")


if __name__ == "__main__":
    main()
