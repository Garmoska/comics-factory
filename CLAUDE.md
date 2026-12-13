# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## What this project is

Comic Factory turns a literary text into an illustrated comic. A LangGraph
workflow runs prompt-driven agents, pauses at four mandatory approval gates,
then deterministically renders pages and PDFs with Pillow. The story,
storyboard, script and layout are produced once and shared; each selected
visual style gets its own style specification, Visual Bible, character and
background plates, panel artwork, pages and PDF.

Default mode is the free offline **demo** (scripted agent answers + Pillow
placeholder artwork). **Live** mode needs only a text-LLM key and
`OPENAI_API_KEY`; the image-forge library is vendored in-tree. `README.md` is
the canonical design/behavior document; read it before changing workflow
semantics.

## Commands

Windows PowerShell, from the repo root. The repo has no lint, format, or
type-check configuration — pytest is the only verification tool.

```powershell
# Setup
python -m venv .venv
.\.venv\Scripts\Activate.ps1
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env          # optional; demo works without it

# Streamlit UI (demo by default)
.\.venv\Scripts\streamlit.exe run app.py

# Entire offline suite (~20 s, no key/network)
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m pytest -q

# One test / one file / keyword selection
.\.venv\Scripts\python.exe -m pytest tests\test_workflow.py::test_full_demo_run_reaches_a_pdf -q
.\.venv\Scripts\python.exe -m pytest tests\test_rendering.py -q
.\.venv\Scripts\python.exe -m pytest -k selective -q
```

The entire suite must pass offline, including the image-forge adapter tests.
There is no external image-forge folder to install; the library lives at
`comic_factory/imagegen/image_forge/`.

Headless CLI (same graph and checkpoints as the UI):

```powershell
.\.venv\Scripts\python.exe cli.py list
.\.venv\Scripts\python.exe cli.py new --file data\demo\little-red-riding-hood.txt --pages 6
.\.venv\Scripts\python.exe cli.py new --file data\demo\little-red-riding-hood.txt `
  --style-file data\styles\classic-fantasy-dnd.md `
  --style-file data\styles\blade-runner.md --pages 2
.\.venv\Scripts\python.exe cli.py status project-001
.\.venv\Scripts\python.exe cli.py approve project-001         # repeat 4×, one per gate
.\.venv\Scripts\python.exe cli.py regenerate project-001 --panel panel-003 --style blade-runner --feedback "Brighter"
.\.venv\Scripts\python.exe cli.py regenerate-assets project-001 --asset "blade-runner::character::char-001"
.\.venv\Scripts\python.exe cli.py edit-line project-001 --line dlg-001 --text "A new line."
.\.venv\Scripts\python.exe cli.py export project-001
```

## Architecture

### Entry points and wiring

- `app.py` (Streamlit) and `cli.py` (argparse) are thin shells. Both call
  `load_settings()` → `build_services()` → `build_workflow()` and then invoke
  the compiled graph with `project_config(project_id)` (thread id = project id).
- `comic_factory/services.py` builds the `Services` bundle (`settings`, `store`,
  `llm`, `image_backend`, optional `progress`). The graph and agents receive
  their dependencies; they never read globals. Tests substitute a `FakeLLM`
  and a recording/placeholder image backend through `build_services(...)`.
- `comic_factory/config.py` is the only place that reads environment variables
  or `.env`; tests pass an explicit `env=` mapping to `load_settings()`. Keys
  must never be logged or written into prompts/manifests (`Settings.redacted()`
  is the only displayable form).
- Each CLI invocation / Streamlit action runs the graph once with a SQLite
  checkpointer (`projects/checkpoints.db`). `app.py` additionally uses the
  `pending-action` session-state pattern: a button records an action and
  reruns; the next page renders with buttons locked, then performs the slow
  graph call. Preserve this to avoid double submissions.

### Workflow

`comic_factory/graph/workflow.py` compiles the graph;
`comic_factory/graph/nodes.py` implements every node and preview payload.

```
START → input_analysis → creative_gate → story_production → storyboard_gate
      → asset_production → asset_gate → image_production → artwork_gate
      → assembly_qa → END
```

- The four `*_gate` nodes build an idempotent preview payload, call
  `interrupt(payload)`, and only then perform side effects; the caller resumes
  with `Command(resume={"action": ...})`. Because LangGraph re-executes a node
  on resume, **any state mutation before the interrupt would run twice** —
  keep all persistence and counters after it.
- Gates support `approve`, `revise`/`regenerate`, and `cancel`. Revision
  counts live in `project.json`; reaching `COMIC_FACTORY_MAX_REVISIONS` moves
  the project to `blocked`, never loops.
- `assembly_qa` always re-letters and re-exports; QA findings do not trigger
  automatic regeneration.
- Node failures return a `failed` state and record the error on the manifest;
  they do not raise out of the graph. `pending_interrupt()` tolerates multiple
  LangGraph snapshot shapes — use it instead of reading interrupts directly.

### Module boundaries

| Area | Responsibility |
| --- | --- |
| `comic_factory/agents/` | One thin class per role over a prompt + contract. Agents do not persist files or know LangGraph. |
| `comic_factory/prompts/agents.py` | Every system prompt. Do not inline prompts in agent modules. |
| `comic_factory/llm/structured.py` | Schema-constrained calls: extract JSON, validate, feed validation errors back, at most two repairs, then raise `StructuredOutputError`. `extra_check` carries cross-object rules (unknown panel ids, ordering) that Pydantic cannot express. |
| `comic_factory/schemas/` | Pydantic v2 contracts, all inheriting `Contract` (`extra="forbid"`). Changing a field ripples into prompts, the demo responder, fixtures and tests. |
| `comic_factory/graph/state.py` | `ComicState` is plain JSON/msgpack dicts (`model_dump(mode="json")`); each node re-validates the models it needs. |
| `comic_factory/storage/project_store.py` | Project folders, atomic writes, version copies, manifest/hashes, dependency records. |
| `comic_factory/rendering/` | Deterministic, model-free: storyboard mockups, panel cropping, bubble placement, page composition, PDF export. |
| `comic_factory/imagegen/forge.py` | Adapter over the vendored `image_forge` package's `generate_one`; also `PlaceholderBackend` for demo/tests. |
| `comic_factory/imagegen/image_forge/` | Vendored image-forge library (config, generate, prompts, postprocess, settings.yaml/examples). Only imports were made package-relative. |
| `comic_factory/demo.py` | `DemoResponder`/`demo_llm()` and placeholder art. Exercises the real graph and contracts without network. |
| `ui/` | Presentation-only: `theme.py` injects the parchment/wood CSS and serves `static/` assets (bundled EB Garamond, desk-by-the-window backdrop, ink logo); `components.py` builds the top bar, collapsed project library, stepper, status badges and section headings as escaped HTML for `st.html`. The app has no sidebar; the top bar holds the brand, a large New project button and the mode pill, and projects open from a collapsed expander on the library screen. Never imports the graph or the store. |

### Style variants (central design constraint)

- The shared base (story analysis, creative direction, storyboard, script,
  layout) must stay style-neutral. With more than one style,
  `input_analysis` passes an empty `StyleSpecification` to the Creative
  Director; only per-style agents receive a real style. Preserve this isolation.
- Per-style artifacts use `artifact_name(base, key)` → `base__<style-key>`
  (`comic_factory/styles.py`). Style keys are filename slugs; `unique_keys()`
  disambiguates collisions.
- UI/CLI selections travel as encoded strings: `<style>::panel-003`,
  `<style>::character::char-001`, `<style>::background::loc-001`. A bare panel
  id means every style. Use `parse_asset`/`parse_panel` rather than splitting
  manually.
- `data/styles/*.md` (except `README.md`) are auto-listed in the UI checklist;
  the CLI requires explicit, repeatable `--style-file`.

### Persistence and selective regeneration

- Layout: `projects/<project-id>/` with `source/`, `analysis/`, `creative/`,
  `storyboard/`, `layout/`, `images/`, `pages/`, `output/comics/`, `versions/`,
  plus `project.json`, `manifest.json`, `deps.json`. `projects/` is gitignored.
- `save_artifact()` writes the current JSON and an immutable
  `versions/<section>__<name>.vNNN.json`, updates the manifest hash, and
  records optional dependency hashes.
- Image work is keyed by dependency hashes in `deps.json` (prompt, style,
  anchor, model, size, quality). Regeneration is skipped when the hash matches
  and the output exists; a dialogue edit must therefore leave panel files
  untouched (tests assert modification times).
- `editing.update_dialogue` only re-letters and re-exports; it never calls an
  image model.

### Gotchas that have caused bugs

1. **LangGraph replaces top-level state keys, it does not deep-merge dicts.**
   Nodes returning `*_by_style` maps must return the complete map (existing
   entries included), not only the styles touched by this run.
2. **Shared-base isolation:** do not pass a concrete style into the Creative
   Director when multiple styles are selected.
3. **Demo responder coupling:** `DemoResponder` reconstructs upstream data by
   parsing labelled JSON blocks (`<label>:\n<json>`) produced by
   `agents/base.block()`. Keep those labels/format when editing prompts, or
   demo mode and most workflow tests break.
4. **Contract strictness:** LLM output with unknown fields is rejected by
   design; update the schema and the prompt contract together.
5. **Windows filesystem:** manifest/version writes are atomic with a retry
   loop for transient `PermissionError`; keep using `_atomic_write`.
6. **Demo is labeled, not hidden:** scripted content is marked in the UI and in
   `StoryAnalysis.interpretations`. Do not make demo output look like a real
   reading of the text.
7. **Image generation is vendored:** import `comic_factory.imagegen.image_forge`
   directly. Do not reintroduce `IMAGE_FORGE_DIR`, `sys.path` mutation or an
   external-folder check; live mode depends only on the OpenAI key.
8. **Streamlit strips inline SVG from `st.html`.** Serve icons from `static/`
   (the book mark is `static/logo-ink.svg`). Keep all custom CSS in
   `ui/theme.py` and hook elements through the `st-key-*` classes or
   `data-testid` attributes—never rely on generated emotion class names.

## Tests

`tests/conftest.py` provides offline fixtures: `settings` (demo mode, tmp
projects dir), `store`, `services`, and `demo_project`. `tests/factories.py`
builds minimal valid contracts; `tests/helpers.py::sequence_llm` returns a
scripted `FakeLLM`. Most workflow tests run the real graph end to end in demo
mode — they are the fastest way to verify routing, gates, state merging and
selective regeneration. Tests isolated from style/image behavior are the place
to add contract-level checks before touching prompts.

`tests/test_workflow.py` covers gates and regeneration scope;
`test_layout.py` layout validation; `test_storage.py` versioning/deps;
`test_rendering.py` panels, bubbles and PDF; `test_images.py` the adapter and
caching; `test_editing.py` dialogue edits; `test_llm_structured.py` lenient
JSON extraction and the schema-repair loop. `README.md` has the full
spec-area → test-file table.
