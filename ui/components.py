"""Small HTML pieces the stock Streamlit widgets cannot express.

Every function returns a string; the caller renders it with ``st.html``. Text
that comes from a project or a widget is always escaped here, because
``st.html`` writes markup rather than text.
"""

from __future__ import annotations

from html import escape

STAGE_LABEL = {
    "created": "Created",
    "input_analysis": "Analysing inputs",
    "creative_approval": "Checkpoint 1 — Creative approval",
    "story_production": "Producing storyboard and layout",
    "storyboard_approval": "Checkpoint 2 — Storyboard & layout approval",
    "asset_production": "Generating characters & backgrounds",
    "asset_approval": "Checkpoint 3 — Characters & backgrounds approval",
    "image_production": "Generating artwork",
    "artwork_approval": "Checkpoint 4 — Artwork approval",
    "assembly": "Assembling pages",
    "complete": "Complete",
    "failed": "Failed",
    "blocked": "Blocked",
}

_SHORT_STATUS = {
    "created": ("muted", "Draft"),
    "input_analysis": ("warn", "Analysing input"),
    "creative_approval": ("warn", "Creative · Awaiting approval"),
    "story_production": ("ok", "Storyboard · In progress"),
    "storyboard_approval": ("warn", "Storyboard · Awaiting approval"),
    "asset_production": ("ok", "Assets · In progress"),
    "asset_approval": ("warn", "Assets · Awaiting approval"),
    "image_production": ("ok", "Artwork · In progress"),
    "artwork_approval": ("warn", "Artwork · Awaiting approval"),
    "assembly": ("ok", "Assembling pages"),
    "complete": ("ok", "Completed"),
    "failed": ("err", "Failed"),
    "blocked": ("err", "Blocked"),
}

# Exactly the four interrupts in comic_factory/graph/workflow.py:
# creative_gate, storyboard_gate, asset_gate, artwork_gate.
_STEPS = (
    ("Creative", "Story & style"),
    ("Storyboard", "Pages & panels"),
    ("Assets", "Characters & backgrounds"),
    ("Artwork", "Final pages"),
)

_STAGE_INDEX = {
    "created": 0,
    "input_analysis": 0,
    "creative_approval": 0,
    "story_production": 1,
    "storyboard_approval": 1,
    "asset_production": 2,
    "asset_approval": 2,
    "image_production": 3,
    "artwork_approval": 3,
    "assembly": 3,
}


def stage_status(stage: str) -> tuple[str, str]:
    """``(tone, label)`` for status pills and sidebar rows."""
    return _SHORT_STATUS.get(stage, ("muted", STAGE_LABEL.get(stage, stage)))


def status_badge_html(stage: str) -> str:
    tone, text = stage_status(stage)
    return f'<span class="cf-status cf-status--{tone}">{escape(text)}</span>'


def _stepper_state(stage: str) -> tuple[int | None, int]:
    if stage == "complete":
        return None, len(_STEPS)
    if stage in {"failed", "blocked"}:
        return None, 0
    active = _STAGE_INDEX.get(stage, 0)
    return active, active


def stepper_html(stage: str) -> str:
    """The four-checkpoint progress trail above the page."""
    active, done = _stepper_state(stage)
    approving = stage.endswith("_approval")
    parts: list[str] = []
    for index, (title, note) in enumerate(_STEPS):
        if index < done:
            state = "done"
            note = "Approved"
        elif index == active:
            state = "active"
            if stage == "created":
                note = "Project setup"
            elif stage == "assembly":
                note = "Assembling pages"
            else:
                note = "Awaiting approval" if approving else "In progress"
        else:
            state = "upcoming"
        glyph = "✓" if state == "done" else str(index + 1)
        parts.append(
            '<div class="cf-step {state}">'
            '<span class="cf-dot">{glyph}</span>'
            '<span class="cf-step-body">'
            '<span class="cf-step-title">{title}</span>'
            '<span class="cf-step-note">{note}</span>'
            "</span></div>".format(
                state=state, glyph=glyph, title=escape(title), note=escape(note)
            )
        )
        if index < len(_STEPS) - 1:
            line_state = "done" if index < done else ""
            parts.append(f'<span class="cf-line {line_state}"></span>')
    return '<div class="cf-stepper">' + "".join(parts) + "</div>"


def title_row_html(title: str, stage: str) -> str:
    return (
        '<div class="cf-title-row">'
        "<div>"
        '<div class="cf-eyebrow">Project</div>'
        f'<h1 class="cf-project-title">{escape(title)}</h1>'
        "</div>"
        f"{status_badge_html(stage)}"
        "</div>"
    )


def section_head(number: int, title: str, subtitle: str = "") -> str:
    sub = f"<p>{escape(subtitle)}</p>" if subtitle else ""
    return (
        '<div class="cf-sec-head">'
        f'<span class="cf-num">{number}</span>'
        f"<div><h3>{escape(title)}</h3>{sub}</div>"
        "</div>"
    )


def page_heading(eyebrow: str, title: str, subtitle: str = "") -> str:
    sub = f'<div class="cf-page-sub">{escape(subtitle)}</div>' if subtitle else ""
    ornament = '<div class="cf-ornament"></div>' if subtitle else ""
    return (
        f'<div class="cf-eyebrow">{escape(eyebrow)}</div>'
        f'<h1 class="cf-page-title">{escape(title)}</h1>'
        f"{sub}{ornament}"
    )


def brand_html() -> str:
    return (
        '<div class="cf-brand">'
        '<span class="cf-brand-mark">'
        '<img src="app/static/logo-ink.svg" alt="" width="26" height="26"/>'
        "</span>"
        '<span class="cf-brand-text">'
        '<span class="cf-brand-name">Comic<br/>Factory</span>'
        '<span class="cf-brand-sub">Story to artwork</span>'
        "</span>"
        "</div>"
    )


def mode_pill(mode: str) -> str:
    live = mode == "live"
    css = "cf-mode--live" if live else "cf-mode--demo"
    label = "Live" if live else "Demo"
    return f'<span class="cf-mode-pill {css}">{label}</span>'


def project_card_html(
    project_id: str,
    title: str,
    stage: str,
    meta: list[str],
) -> str:
    tone, text = stage_status(stage)
    chips = "".join(
        f'<span class="cf-chip">{escape(item)}</span>' for item in meta
    )
    return (
        '<div class="cf-project-card-id">'
        f"{escape(project_id)}</div>"
        f'<div class="cf-project-card-title">{escape(title)}</div>'
        '<div class="cf-project-card-status">'
        f'<span class="cf-status cf-status--{tone}">{escape(text)}</span></div>'
        f'<div class="cf-chips">{chips}</div>'
    )


def empty_state_html(title: str, body: str) -> str:
    return (
        '<div class="cf-empty">'
        f"<h3>{escape(title)}</h3>"
        f"<p>{escape(body)}</p>"
        "</div>"
    )


def demo_ribbon() -> str:
    return (
        '<div class="cf-demo-ribbon">'
        "<span><b>Offline demo.</b> Agent answers are scripted and artwork is a "
        "placeholder; nothing is sent to a paid API. Add a key to "
        "<code>.env</code> and set <code>COMIC_FACTORY_MODE=live</code> for "
        "real generation.</span>"
        "</div>"
    )


def palette_chips(colours: list[str]) -> str:
    return "".join(
        f'<span class="cf-swatch" style="background:{escape(colour)}" '
        f'title="{escape(colour)}"></span>'
        for colour in colours[:12]
    )


def style_card_toggle_script() -> str:
    """Make the whole style card toggle its checkbox.

    One delegated listener, installed once per browser session, handles clicks
    that did not land on the checkbox itself; clicking the label or the box
    still goes through Streamlit's own widget handling. Only the stable
    ``st-key-cf_style_*`` card class and ``stCheckbox`` test id are used, so
    the script does not depend on Streamlit's internal layout wrappers.
    """
    return """
<script>
(function () {
  if (window.__cfStyleCardToggle) return;
  window.__cfStyleCardToggle = true;
  document.addEventListener('click', function (event) {
    var target = event.target;
    if (!target || !target.closest) return;
    var card = target.closest('[class*="st-key-cf_style_"]');
    if (!card) return;
    if (target.closest('[data-testid="stCheckbox"] label')) return;
    var input = card.querySelector(
      '[data-testid="stCheckbox"] input[type="checkbox"]'
    );
    if (input) input.click();
  });
})();
</script>
"""
