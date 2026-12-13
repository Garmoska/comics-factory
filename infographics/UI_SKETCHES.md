# Comic Factory UI sketches

These are visual explorations only. They do not change the Streamlit UI or its behavior.

## Current UI foundation

The existing app is a wide Streamlit workspace with a project list in the sidebar. The main view switches among new-project setup, four required approval checkpoints (creative direction, storyboard/layout, characters/backgrounds, artwork), progress/recovery states and a completed comic with previews and PDF downloads. Approvals and request-changes actions are central to the workflow.

## Woodland directions

See [`ui-sketches-woodland.png`](ui-sketches-woodland.png). Three alternatives follow `CODING_CORGI_WOODLAND_STYLE.md`:

1. **Workshop** — Put project setup into a guided creation bench. A small storybook illustration gives warmth while the form remains the focus.
2. **Approval trail** — Make the active checkpoint unmistakable. The storyboard preview leads, with scene navigation, review notes and approval actions close by.
3. **Story desk** — Treat character references and background plates as an art director’s contact sheet, then approve them as a set.

All three use linen, sand, wood, bark and restrained forest green, with scenery kept at the edges of the work area.

## Pembroke Golden directions

See [`ui-sketches-pembroke-golden.png`](ui-sketches-pembroke-golden.png). Two alternatives follow `CODING_CORGI_PEMBROKE_GOLDEN_STYLE.md`:

1. **Sunny atelier** — A numbered, guided project-creation form with a story preview and style-guide choices.
2. **Storybook desk** — A preview-led artwork approval screen, pairing a large comic page with quality signals and page-specific regeneration/revision controls.

These use cream, biscuit, honey, copper, chestnut and cocoa, with olive accents. The style guide prohibits animal mascots, so the sketches use books, flowers and woodland scenery instead.

## Combined overview

[`ui-sketches-overview.png`](ui-sketches-overview.png) is an initial five-concept overview. The dedicated boards above are the cleaner references for comparing each style separately.

## Design notes

The sketches are illustrative mockups, not pixel-accurate Streamlit screens. Their labels and example content may differ from app data. A real redesign should preserve the current four approval gates, project state/status, change-request path, recovery behavior and per-style outputs while progressively replacing the current dense forms and tables with stronger previews and clearer stage context.
