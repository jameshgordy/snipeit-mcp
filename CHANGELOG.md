# Changelog

All notable changes to the Snipe-IT MCP Server will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.3] - 2026-12-11

### Fixed
- `manage_fields` `create` and `update` dropped the field display and behavior
  flags (`show_in_listview`, `show_in_requestable_list`, `display_in_user_view`,
  `display_checkout`, `display_checkin`, `display_audit`, `auto_add_to_fieldsets`,
  `is_unique`), so they could not be set through the tool. `FieldData` now
  accepts every fillable `CustomField` attribute, as verified against Snipe-IT
  v8.8.3, v8.8.5 and v8.8.6. Thanks to @dillon-e (#40).
- `FieldData` rejected the `markdown-textarea`, `date_picker` and
  `datetime_picker` elements and the `DATETIME`, `PHONE` and `FAX` formats that
  Snipe-IT v8.8.3 and later support. They are now accepted. A `DATE` field must
  use `date_picker` and a `DATETIME` field must use `datetime_picker`.
  Thanks to @dillon-e (#40).

## [2.0.2] - 2026-11-16

### Fixed
- `manage_fields` `associate` and `disassociate` called routes that do not exist
  in Snipe-IT (`fields/{id}/associate/{fieldset_id}`), so both actions always
  failed. They now POST to `fields/{id}/associate` and `fields/{id}/disassociate`
  with `fieldset_id` in the request body, as verified against Snipe-IT v8.8.3.
  Thanks to @dillon-e (#38).

## [2.0.1] - 2026-11-13

Re-release of the judgment-backed data-quality tools from the withdrawn 2.0.0,
on top of the 1.9.1 to 1.9.5 fixes. See the 2.0.0 entry below for the full
description of `find_duplicates`, `match_records` and the judgment backends.
No breaking changes: the two tools appear only when a backend is configured,
and an unconfigured server presents the same 40 tools as 1.9.5.

### Added
- `find_duplicates` and `match_records` (optional, read-only), with the
  `systemone` and `openai` judgment backends, as described under 2.0.0.

### Changed
- System One wire contract re-verified against `typesafe-sdk` 0.7.5 (was
  0.7.2): path, request body, answer shapes, environment variable names and
  defaults are unchanged. The SDK's new `box` question type and `assets`
  field are not used.

## [1.9.5] - 2026-11-13

### Added
- `LICENSE` file with the MIT licence text. The project has declared MIT in
  `pyproject.toml` and the README since 0.2.0, but without the file GitHub
  reported no licence and the package could not be redistributed. Requested
  in #34.

## [1.9.4] - 2026-11-07

### Fixed
- `manage_fieldsets` `fields` called `GET fieldsets/{id}/fields`, which Snipe-IT
  does not route (HTTP 404 "Resource not found"). `routes/api.php` registers
  `api.fieldsets.fields` as POST only, so the tool now sends
  `POST fieldsets/{id}/fields`. Verified against v8.8.3; the route was GET in
  v5 and has been POST since v6.0.0. Reported in #32.

## [1.9.3] - 2026-10-26

### Fixed
`manage_imports` brought in line with Snipe-IT v8.8.1, whose `ImportController`
has only `index`, `store`, `process` and `destroy`.
- `list` crashed with `'list' object has no attribute 'get'`: the index returns
  a bare JSON array, not `{rows: [...]}`.
- `get` called `GET imports/{id}`, which is routed but has no controller method
  (HTTP 500). It now picks the import out of the list, which already carries
  the header row, first row and saved mapping.
- `process` sent no body, so Snipe-IT rejected it ("The import-type field is
  required"). It now takes `import_data` and sends `import-type`,
  `column-mappings`, `run-backup`, `import-update`, `import-preserve-blanks`
  and `send-welcome`. Row errors (HTTP 500 `{"status": "import-errors"}`) are
  reported with Snipe-IT's messages and tally instead of a bare "500 Server Error".

### Removed
- `manage_imports` `update`: `PATCH imports/{id}` has no controller method
  (HTTP 500). Snipe-IT saves the column mapping when the import is processed,
  so pass `import_data` to `process` instead.

### Changed
- `ImportData.import_type` accepts every v8.8.1 importer (adds `assetHistory`,
  `assetModel`, `supplier`, `manufacturer`, `category`); new `update_existing`,
  `preserve_blanks` and `send_welcome` options.

## [1.9.2] - 2026-10-26

### Fixed
File tools brought in line with Snipe-IT v8.8.1, which routes every object's
files through `{type}/{id}/files` (`UploadedFilesController`).
- `model_files` `upload` sent a single `file` field. The controller loops over
  `file[]`, so nothing was attached, yet the tool reported success because it
  never checked Snipe-IT's HTTP 200 `{"status": "error"}`. It now uses
  `SnipeITDirectAPI.upload_files`. `delete` now calls
  `DELETE models/{id}/files/{file_id}/delete` (the `/delete` was missing).
- `license_files` called `licenses/{id}/upload` and `licenses/{id}/uploads[/{file_id}]`,
  which v8.8.1 does not route. Upload, list, download and delete now use
  `licenses/{id}/files`, `.../files/{file_id}` and `.../files/{file_id}/delete`.
- `manage_imports` `upload` sent `file`. `ImportController::store` loops over
  `files[]`, so Snipe-IT answered 422 "no files". It now sends `files[]`.
- `model_files` / `license_files` `list` returned `notes: null` for every file;
  the API field is `note`.
- `model_files` / `license_files` `download` saved Snipe-IT's JSON error body
  (HTTP 200 `{"status": "error"}`) as the downloaded file. The new
  `SnipeITDirectAPI.download_file` raises on it instead.

### Changed
- `SnipeITDirectAPI.upload_files` takes a `field` argument (default `file[]`).

## [1.9.1] - 2026-10-26

### Fixed
- `asset_files` `upload` failed every time with "Snipe-IT error: Invalid JSON"
  and attached nothing. The snipeit-api SDK's `assets.upload_files` posts
  multipart through a session whose default `Content-Type: application/json`
  replaces the multipart boundary. Uploads now go through the new
  `SnipeITDirectAPI.upload_files`, which sends `file[]` multipart fields to
  `POST /api/v1/hardware/{id}/files` without the JSON content type and raises
  on Snipe-IT's HTTP 200 `{"status": "error"}` replies like `_request` does.
## [2.0.0] - 2026-09-28 [WITHDRAWN]

Published on 2026-09-28 and withdrawn the same day; the GitHub release, tag
and container image were removed. Re-released as 2.0.1.

No breaking changes: the major version marks the new optional judgment-model
capability. Existing configurations, tools, and payloads behave exactly as in
1.9.0; the two new tools appear only when a backend is configured.

### Added
- **Data-quality tools backed by a judgment model** (optional). The tools ask
  typed questions with a probability per option and are hidden from
  `tools/list` until a backend is configured, so an unconfigured server
  presents the same 40 tools as before.
  - `find_duplicates`: pairwise duplicate detection over manufacturers, models,
    suppliers, locations, categories, companies or departments. Candidate pairs
    are chosen in code (all pairs for small tables; token/prefix blocking with a
    lexical-similarity threshold otherwise, capped by `max_pairs` and at 20 000
    comparisons), then judged on a three-level entity-alignment rubric
    (different / possibly the same / same) plus a name-variant probability.
    Returns `duplicates`, `review` and `different_count` with score, confidence,
    confidence band, both records (with item counts) and a per-type
    `resolution_hint` for merging in Snipe-IT. Categories of different types
    are never compared; models sharing a `model_number` are always compared.
  - `match_records`: resolves free-text names to existing record ids. The
    lexically closest records (default 50, max 254) are offered as options
    together with an explicit `none`; verdicts `accept` (confidence ≥ 0.9),
    `review`, `none`. A choice outside the offered options is reported as an
    error, never as a match.
  - Both tools are read-only with respect to Snipe-IT, report `backend`,
    `model`, `calibrated`, `confidence_source`, `usage` and `elapsed_seconds`,
    and stop submitting work when `JUDGMENT_TIME_BUDGET` (default 300 s) runs
    out, listing skipped items in `errors`. Users are deliberately not
    supported (personal data).
- **Pluggable judgment backends** (`snipeit_mcp.judgment`, selected with
  `JUDGMENT_BACKEND`), no new dependencies:
  - `systemone` (default): the `POST /v1/systemone` protocol of TypeSafe Jev,
    also served by self-hosted open-weight System One models (Laya, CLM,
    Rapid-MLX, openjev). Calibrated probabilities. The `TYPESAFE_API_KEY`,
    `TYPESAFE_BASE_URL`, `TYPESAFE_DEFAULT_MODEL` and `TYPESAFE_TIMEOUT`
    variables of the official SDK are accepted as aliases, so a plain
    `TYPESAFE_API_KEY` enables Jev. Wire contract verified against
    `typesafe-sdk` 0.7.2.
  - `openai`: any OpenAI-compatible `/chat/completions` server with JSON-schema
    structured outputs (Ollama, vLLM, LM Studio, llama.cpp, OpenRouter,
    OpenAI). Questions are rendered into a prompt with a strict response
    schema; the reply is validated against the question definitions and
    converted to the System One answer shapes. Confidence is the model's
    self-reported value, or vote frequency across `JUDGMENT_SAMPLES` runs; both
    are reported as `calibrated: false`.
  - Shared HTTP plumbing: pooled `requests.Session` per backend, retries on
    408/429/5xx and all transport errors (2 retries, exponential backoff,
    `Retry-After` / `retry-after-ms` honoured), readable error messages for
    401/404/422/429 with configuration hints.
- Snipe-IT list pagination for the new tools terminates on the server-reported
  total rather than on a short page, so instances with `MAX_RESULTS` below 500
  are still fully scanned. Endpoints, transformer fields and the page cap
  verified against Snipe-IT v8.7.2.
- README: "Data Quality" feature section and an "Optional — judgment backend for
  the data-quality tools" configuration section with a backend comparison
  table, per-backend examples, a data-leaves-your-network warning, cost/limit
  notes and how to read confidence bands and the `calibrated` flag.

## [1.9.0] - 2026-08-27

### Added
- **Multi-identity mode** (Mode C, `AuthMode.MULTI_IDENTITY`): one container
  serves all people, each with their own Snipe-IT personal access token.
  Identities come from `SNIPEIT_IDENTITY_<KEY>_*` environment variables (or a
  `SNIPEIT_IDENTITIES_FILE` JSON file, which wins over env vars). The HTTP
  auth layer validates `Authorization: Bearer <mcp_token>` per request
  (401 + `WWW-Authenticate: Bearer` before any tool runs, constant-time token
  comparison) and resolves the request's Snipe-IT PAT via a request-scoped
  context variable. Supports per-identity tool allowlists and a read-only
  flag (enforced at call time and in `tools/list`), plus an unauthenticated
  `GET /healthz` endpoint for healthchecks.
- **Audit log**: one JSON line per tool call on the `snipeit_mcp.audit`
  logger (stderr) — identity, tool, action, outcome, duration, and a SHA-256
  digest of the arguments. Arguments themselves and any token values are
  never logged.
- `deploy/docker-compose.yml`: one-container multi-identity deployment
  example — no published ports, networks `egress` + external
  `metamcp_metamcp-internal`, healthcheck against `/healthz`.
- `.github/workflows/build.yml`: builds and pushes
  `ghcr.io/jameshgordy/snipeit-mcp:<tag>` and `:latest` (linux/amd64) on
  version tags.

### Changed
- Pinned the `snipeit-api` dependency from `@main` to the fixed commit
  `11cd643d6c961fe51ca91a5f9e1a688e5c9a4a30` (the version already in the lock
  file). Upstream main has moved past this SHA since (96 commits, including a
  breaking httpx-based client migration towards snipeit-api 0.2) — adopting
  it is a deliberate follow-up, not a silent bump.
- `SnipeITAuthConfig.from_env()` now resolves in the order OAuth →
  multi-identity → API key; configuring OAuth **and** identities fails at
  startup (mutually exclusive). Multi-identity mode requires HTTP transport,
  analogous to OAuth.

## [1.8.0] - 2026-08-24

### Added
- **Predefined Kits** (`manage_kits`): CRUD for kits plus kit content
  management — attach/detach/re-quantity models, licenses, accessories, and
  consumables. (Kit checkout has no API endpoint in Snipe-IT; it remains
  UI-only.)
- **Bulk Asset Operations** (`bulk_asset_operations`): bulk edit
  (`PATCH /hardware/bulk`) and bulk audit (`POST /hardware/audit/bulk`) across
  many assets at once — both endpoints added in Snipe-IT v8.7.
- **Maintenance lifecycle** (`asset_maintenance`): new `list`, `get`, `update`,
  `delete`, and `complete` actions alongside `create` (complete requires
  Snipe-IT v8.7+).
- **Checkout request queries** (`asset_requests`): new `list` (own pending
  requests) and `requestable` (assets the user may request) actions.
- List responses now include `total_pages` and `current_page` in their
  pagination metadata.

### Changed
- `asset_maintenance` create now uses the `/maintenances` API directly and
  sends the completion date under both `completion_date` (pre-v8.7) and
  `expected_completion_date` (v8.7 renamed the field), so it works on either
  side of the rename.

### Fixed
- `asset_requests` was calling `hardware/{id}/request` endpoints that do not
  exist in Snipe-IT v8; it now uses the correct `account/request/{id}` and
  `account/request/{id}/cancel` routes.

## [1.7.1] - 2026-08-24

### Fixed
- `status_summary` no longer calls the removed `statuslabels/assets` endpoint
  (gone in Snipe-IT v8); it now aggregates `assets_count` from the paginated
  `statuslabels` listing and returns `summary`, `status_labels`, and
  `total_assets`. Fixes #18.
- Direct API requests now raise an error when Snipe-IT returns HTTP 200 with a
  `{"status": "error", ...}` payload, so wrapped API failures are no longer
  reported as `"success": true`.

## [1.7.0] - 2026-06-08

### Changed
- Upgraded the FastMCP dependency to 3.x (`fastmcp>=3.0.0,<4.0.0`); FastMCP 2.x
  is no longer supported. The `SNIPEIT_ALLOWED_TOOLS` whitelist was reworked to
  use FastMCP 3's tool visibility controls (`enable`/`disable`) in place of the
  removed private tool registry — disabled tools stay registered but are hidden
  from clients — and behaves the same as before from a user's perspective. The
  public tool set, input schemas, and stdio transport are unchanged.

## [1.2.0] - 2025-01-21

### Added
- **Asset Lookup Enhancements**
  - Direct bytag/byserial API endpoints for reliable barcode scanning workflows
  - Filter parameters: status_id, model_id, company_id, location_id, category_id, manufacturer_id, assigned_to
  - Documented sortable columns for asset listing

- **CSV Import Management** (`manage_imports`)
  - Upload CSV files for bulk import
  - Map columns to Snipe-IT fields
  - Process imports with optional database backup
  - List, get, update, and delete import files

- **Relationship Query Endpoints**
  - `manage_locations`: Added `assets` and `users` actions to list items by location
  - `manage_status_labels`: Added `assets` action to list assets by status
  - `manage_models`: Added `assets` action to list assets by model
  - `status_summary`: New tool to get asset counts grouped by status label

- **Asset Checkout Requests** (`asset_requests`)
  - Submit checkout requests for requestable assets
  - Cancel pending checkout requests

- **User Management Enhancements**
  - `user_assets`: Added `consumables` and `eulas` options
  - `user_two_factor`: New tool to reset user 2FA (admin function)

- **Audit Tracking** (`audit_tracking`)
  - List assets due for audit
  - List overdue assets
  - Summary view with counts and sample assets

- **System Administration Tools**
  - `system_info`: Get Snipe-IT version information
  - `manage_backups`: List and download database backups
  - `ldap_operations`: LDAP sync and connection testing

- **Model File Attachments** (`model_files`)
  - Upload, list, download, and delete files attached to asset models

- **Custom Field Ordering**
  - `manage_fieldsets`: Added `reorder` action to control field display order

- **New Pydantic Models**
  - `ImportData` for import configuration
  - `AssetRequestData` for checkout request details

### Changed
- Server now provides 39 comprehensive tools (up from 29)
- Updated module docstring with complete tool listing
- Version bumped to 1.2.0

### Technical
- Added test suite with pytest
- Added test dependencies as optional extras

## [0.3.0] - 2025-01-06

### Added
- **User Management Tools**
  - `manage_users` - Full CRUD for users with restore and /me endpoint
  - `user_assets` - Get all assets, accessories, licenses checked out to a user

- **Component Tools**
  - `manage_components` - CRUD operations for components (RAM, drives, etc.)
  - `component_operations` - Checkout/checkin components to assets

- **Organization Tools**
  - `manage_companies` - CRUD operations for multi-tenant company management
  - `manage_departments` - CRUD operations for organizational departments
  - `manage_groups` - CRUD operations for permission groups

- **Custom Field Tools**
  - `manage_fields` - CRUD for custom fields with associate/disassociate actions
  - `manage_fieldsets` - CRUD for fieldsets with field listing

- **Reporting Tools**
  - `activity_reports` - Query activity logs with filtering by type, target, action

- **New Pydantic Models**
  - UserData, ComponentData, ComponentCheckout, CompanyData
  - DepartmentData, GroupData, FieldData, FieldsetData

### Changed
- Server now provides 29 comprehensive tools (up from 19)
- Updated module docstring with complete tool listing
- Version bumped to 0.3.0

## [0.2.0] - 2025-01-06

### Added
- `manage_licenses` tool for comprehensive license CRUD operations
- `license_seats` tool for managing license seat assignments (checkout/checkin)
- `license_files` tool for license file attachment management
- `manage_accessories` tool for accessory CRUD operations
- `accessory_operations` tool for accessory checkout/checkin to users
- `manage_categories` tool for category management across all item types
- `manage_manufacturers` tool for manufacturer information management
- `manage_models` tool for asset model management
- `manage_status_labels` tool for status label configuration
- `manage_locations` tool for physical location management
- `manage_suppliers` tool for supplier information management
- `manage_depreciations` tool for depreciation schedule management
- `SnipeITDirectAPI` class for extended API endpoint support

### Changed
- Updated snipeit-python-api dependency to GitHub source
- Expanded tool documentation in module docstring

## [0.1.0] - 2025-01-03

### Added
- Initial implementation of Snipe-IT MCP Server
- `manage_assets` tool for comprehensive asset CRUD operations
- `asset_operations` tool for asset state management (checkout, checkin, audit, restore)
- `asset_files` tool for file attachment management
- `asset_labels` tool for generating printable PDF labels
- `asset_maintenance` tool for maintenance record management
- `asset_licenses` tool for viewing licenses associated with assets
- `manage_consumables` tool for consumable CRUD operations
- Comprehensive error handling with structured responses
- Type-safe Pydantic models for all tool inputs
- Environment variable configuration for Snipe-IT credentials

### Technical Details
- Built with FastMCP 2.x
- Uses snipeit-python-api for backend API communication
- Python 3.11+ required
- UV package manager support
- Stdio transport for MCP communication

[2.0.3]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/2.0.3
[2.0.2]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/2.0.2
[2.0.1]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/2.0.1
[1.9.5]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.9.5
[1.9.4]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.9.4
[1.9.3]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.9.3
[1.9.2]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.9.2
[1.9.1]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.9.1
[1.8.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.8
[1.7.1]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.7.1
[1.7.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/1.7
[1.2.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/v1.2.0
[0.3.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/v0.3.0
[0.2.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/v0.2.0
[0.1.0]: https://github.com/jameshgordy/snipeit-mcp/releases/tag/v0.1.0
