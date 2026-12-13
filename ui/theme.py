"""The Comic Factory visual theme.

One place for the parchment-and-wood look: bundled EB Garamond, the desk by
the window backdrop, and a floating "page" for the main content. Navigation
lives in a top bar and a projects landing screen, so the illustration stays
visible on both sides of the page. Everything is plain CSS injected once per
run with ``st.html``; no workflow code depends on it, and the app still works
if the images or fonts are missing.

Replace ``static/background.jpg`` to change the backdrop; the CSS scales it to
cover the viewport.
"""

from __future__ import annotations

import streamlit as st

# The same file is a variable font; one face covers both weights.
_FONT_NORMAL = "app/static/fonts/SlGUmQSNjdsmc35JDF1K5GR1SDk.woff2"
_FONT_NORMAL_CY = "app/static/fonts/SlGUmQSNjdsmc35JDF1K5GRxSDktYw.woff2"
_FONT_ITALIC = "app/static/fonts/SlGFmQSNjdsmc35JDF1K5GRwUjcdlttVFm-rI7e8QL99U6g.woff2"
_FONT_ITALIC_CY = "app/static/fonts/SlGFmQSNjdsmc35JDF1K5GRwUjcdlttVFm-rI7e8QL95U6ingQ.woff2"

_LEAF_ORNAMENT = (
    "url(\"data:image/svg+xml,"
    "%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 14'%3E"
    "%3Cpath d='M2 7h34M60 7h34' stroke='%23a98a5c' stroke-width='1.2' "
    "stroke-linecap='round'/%3E"
    "%3Cpath d='M48 2c4 2.4 8 5 8 5s-4 2.6-8 5c-4-2.4-8-5-8-5s4-2.6 8-5z' "
    "fill='%236e8b4f'/%3E%3C/svg%3E\")"
)

_CSS = f"""
@font-face {{
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url('{_FONT_NORMAL}') format('woff2');
}}
@font-face {{
  font-family: 'EB Garamond';
  font-style: normal;
  font-weight: 400 700;
  font-display: swap;
  src: url('{_FONT_NORMAL_CY}') format('woff2');
  unicode-range: U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116;
}}
@font-face {{
  font-family: 'EB Garamond';
  font-style: italic;
  font-weight: 400;
  font-display: swap;
  src: url('{_FONT_ITALIC}') format('woff2');
}}
@font-face {{
  font-family: 'EB Garamond';
  font-style: italic;
  font-weight: 400;
  font-display: swap;
  src: url('{_FONT_ITALIC_CY}') format('woff2');
  unicode-range: U+0301, U+0400-045F, U+0490-0491, U+04B0-04B1, U+2116;
}}

:root {{
  --cf-ink: #3f2f23;
  --cf-ink-soft: #6b5744;
  --cf-muted: #8d7860;
  --cf-parchment: #f7efdf;
  --cf-parchment-deep: #efe2c8;
  --cf-card: #fffbf3;
  --cf-card-2: #fdf6e8;
  --cf-line: #ddc9a7;
  --cf-line-soft: #eadcc2;
  --cf-wood: #5c4128;
  --cf-wood-deep: #45301d;
  --cf-cream: #f7eeda;
  --cf-leaf: #6e8b4f;
  --cf-leaf-deep: #546e3b;
  --cf-gold: #c19245;
  --cf-gold-soft: #d9b678;
  --cf-danger: #a4493a;
  --cf-shadow: 0 20px 52px rgba(63, 44, 24, 0.18);
}}

html, body, .stApp, .stApp button, .stApp input, .stApp textarea,
.stApp select, .stApp [data-baseweb] {{
  font-family: 'EB Garamond', Georgia, 'Times New Roman', serif !important;
}}

.stApp {{
  color: var(--cf-ink);
  background-color: var(--cf-parchment);
  background-image:
    radial-gradient(1200px 760px at 50% 38%, rgba(255, 250, 233, 0.18), transparent 70%),
    linear-gradient(180deg, rgba(247, 239, 223, 0.16) 0%, rgba(239, 226, 200, 0.26) 100%),
    url('app/static/background.jpg');
  background-size: cover;
  background-position: center;
  background-attachment: fixed;
  background-repeat: no-repeat;
}}

.stApp::before {{
  content: "";
  position: fixed;
  inset: 0;
  pointer-events: none;
  opacity: 0.35;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='160' height='160'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.8' numOctaves='2' stitchTiles='stitch'/%3E%3C/filter%3E%3Crect width='160' height='160' filter='url(%23n)' opacity='0.05'/%3E%3C/svg%3E");
  z-index: 0;
}}

[data-testid="stAppViewContainer"], [data-testid="stMain"] {{
  background: transparent;
}}

[data-testid="stHeader"] {{
  background: transparent;
}}
[data-testid="stToolbar"] {{
  right: 0.8rem;
}}
#MainMenu, footer {{
  visibility: hidden;
}}

/* ------------------------------------------------------------ main page */
[data-testid="stMainBlockContainer"], .block-container {{
  max-width: 1140px;
  padding: 2.1rem 2.5rem 2.8rem;
  margin-top: 1.1rem;
  margin-bottom: 2.2rem;
  background:
    linear-gradient(180deg, rgba(255, 252, 245, 0.97), rgba(250, 242, 227, 0.97));
  border: 1px solid var(--cf-line);
  border-radius: 26px;
  box-shadow: var(--cf-shadow);
}}

/* --------------------------------------------------------------- top bar */
.cf-brand {{
  display: flex;
  align-items: center;
  gap: 0.7rem;
  padding: 0.1rem 0;
}}
.cf-brand-mark {{
  width: 44px;
  height: 44px;
  flex: 0 0 auto;
  border-radius: 12px;
  display: grid;
  place-items: center;
  background: #fffaf0;
  border: 1px solid var(--cf-line);
}}
.cf-brand-text {{
  display: flex;
  flex-direction: column;
}}
.cf-brand-name {{
  display: block;
  font-size: 1.5rem;
  font-weight: 600;
  line-height: 1.02;
  color: var(--cf-ink);
  letter-spacing: 0.01em;
}}
.cf-brand-sub {{
  display: block;
  margin-top: 0.3rem;
  font-size: 0.66rem;
  letter-spacing: 0.17em;
  text-transform: uppercase;
  color: var(--cf-muted);
}}
.cf-brand-mark img {{ display: block; }}

.st-key-cf_top_new button {{
  min-height: 3.1rem;
  padding: 0.7rem 1.6rem;
  border-radius: 14px;
  font-size: 1.08rem;
  font-weight: 600;
  box-shadow: 0 8px 22px rgba(79, 104, 54, 0.26);
}}
.cf-mode-wrap {{
  display: flex;
  justify-content: flex-end;
  padding-right: 0.15rem;
}}
.cf-mode-pill {{
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  padding: 0.2rem 0.68rem;
  border-radius: 999px;
  border: 1px solid var(--cf-line);
  font-size: 0.78rem;
  font-weight: 500;
  white-space: nowrap;
}}
.cf-mode-pill::before {{
  content: "";
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: currentColor;
}}
.cf-mode--live {{ background: #eef4e2; color: #4e6a38; border-color: #cbdcb4; }}
.cf-mode--demo {{ background: #fbf0d8; color: #8a6426; border-color: #e8d3a6; }}

/* --------------------------------------------------------- project cards */
[class*="st-key-cf_project_card_"] {{
  background: #fffdf7;
  border: 1px solid var(--cf-line-soft);
  border-radius: 16px;
  padding: 1rem 1.1rem 0.95rem;
  min-height: 176px;
  transition: transform 0.16s ease, box-shadow 0.16s ease, border-color 0.16s ease;
}}
[class*="st-key-cf_project_card_"]:hover {{
  transform: translateY(-2px);
  border-color: var(--cf-gold-soft);
  box-shadow: 0 12px 26px rgba(90, 64, 36, 0.13);
}}
[class*="st-key-cf_project_card_"] .stButton > button {{
  width: 100%;
}}
.cf-project-card-id {{
  font-size: 0.66rem;
  font-weight: 600;
  letter-spacing: 0.17em;
  text-transform: uppercase;
  color: var(--cf-muted);
}}
.cf-project-card-title {{
  margin: 0.15rem 0 0.55rem;
  font-size: 1.28rem;
  font-weight: 600;
  line-height: 1.15;
  color: var(--cf-ink);
}}
.cf-project-card-status {{ margin-bottom: 0.55rem; }}
.cf-empty {{
  text-align: center;
  padding: 2.2rem 1rem 1.4rem;
}}
.cf-empty h3 {{
  margin: 0 0 0.35rem;
  font-size: 1.5rem;
}}
.cf-empty p {{
  margin: 0 auto;
  max-width: 34rem;
  color: var(--cf-muted);
}}
.cf-style-source {{
  margin: -0.15rem 0 0.5rem 0.9rem;
  font-family: "Cascadia Mono", Consolas, monospace;
  font-size: 0.74rem;
  color: var(--cf-muted);
  word-break: break-all;
}}

/* ----------------------------------------------------------- typography */
.stApp h1, .stApp h2, .stApp h3, .stApp h4 {{
  font-family: 'EB Garamond', Georgia, serif;
  color: var(--cf-ink);
  letter-spacing: -0.005em;
}}
.stApp h1 {{ font-size: 2.2rem; font-weight: 600; }}
.stApp h2 {{ font-size: 1.62rem; font-weight: 600; }}
.stApp h3 {{ font-size: 1.28rem; font-weight: 600; }}
.stApp p, .stApp li {{ line-height: 1.55; }}
.stApp [data-testid="stCaptionContainer"] p {{
  color: var(--cf-muted);
  font-size: 0.86rem;
  font-style: italic;
}}
.stApp a {{ color: var(--cf-leaf-deep); }}
.stApp code {{
  background: #f2e6cd;
  color: #5b432a;
  border-radius: 6px;
  padding: 0.08em 0.35em;
  font-size: 0.86em;
}}

.cf-eyebrow {{
  font-size: 0.68rem;
  font-weight: 600;
  letter-spacing: 0.19em;
  text-transform: uppercase;
  color: var(--cf-muted);
}}
.cf-page-title {{
  margin: 0.15rem 0 0.2rem;
  font-size: 2.45rem;
  font-weight: 600;
  line-height: 1.06;
  color: var(--cf-ink);
}}
.cf-page-sub {{
  margin: 0 0 0.55rem;
  font-size: 1rem;
  color: var(--cf-ink-soft);
  max-width: 46rem;
}}
.cf-ornament {{
  width: 96px;
  height: 14px;
  margin: 0.35rem 0 0.3rem;
  background: {_LEAF_ORNAMENT} center / contain no-repeat;
  opacity: 0.8;
}}

/* -------------------------------------------------------------- title row */
.cf-title-row {{
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 1rem;
  margin: 0.1rem 0 0.2rem;
}}
.cf-project-title {{
  margin: 0.05rem 0 0;
  font-size: 2.4rem;
  font-weight: 600;
  line-height: 1.04;
  color: var(--cf-ink);
}}
.cf-status {{
  border-radius: 999px;
  padding: 0.3rem 0.85rem;
  font-size: 0.84rem;
  font-weight: 500;
  white-space: nowrap;
  border: 1px solid var(--cf-line);
  background: #fffaf0;
  color: var(--cf-ink-soft);
}}
.cf-status--ok {{ background: #eef4e2; color: #4e6a38; border-color: #cbdcb4; }}
.cf-status--warn {{ background: #fbf0d8; color: #8a6426; border-color: #e8d3a6; }}
.cf-status--err {{ background: #f8e5de; color: #9a4535; border-color: #e8c4b8; }}
.cf-status--muted {{ background: #f4ecdc; color: #7a6650; border-color: #e2d2b8; }}

/* ---------------------------------------------------------------- stepper */
.cf-stepper {{
  display: flex;
  align-items: center;
  gap: 0.3rem;
  flex-wrap: wrap;
  margin: 0.35rem 0 1.4rem;
}}
.cf-step {{
  display: flex;
  align-items: center;
  gap: 0.55rem;
  padding: 0.15rem 0.1rem;
}}
.cf-dot {{
  width: 32px;
  height: 32px;
  flex: 0 0 auto;
  border-radius: 50%;
  display: grid;
  place-items: center;
  border: 1.5px solid var(--cf-line);
  background: #fffaf0;
  color: var(--cf-muted);
  font-size: 0.92rem;
  font-weight: 600;
}}
.cf-step.done .cf-dot {{
  background: var(--cf-leaf);
  border-color: var(--cf-leaf-deep);
  color: #fdf9ee;
}}
.cf-step.active .cf-dot {{
  background: var(--cf-wood);
  border-color: var(--cf-wood);
  color: var(--cf-cream);
  box-shadow: 0 0 0 4px rgba(92, 65, 40, 0.13);
}}
.cf-step-body {{ display: flex; flex-direction: column; line-height: 1.12; }}
.cf-step-title {{ font-size: 1rem; font-weight: 600; color: var(--cf-ink); }}
.cf-step-note {{ font-size: 0.73rem; color: var(--cf-muted); letter-spacing: 0.02em; }}
.cf-step.upcoming .cf-step-title {{ color: var(--cf-muted); font-weight: 500; }}
.cf-step.upcoming .cf-step-note {{ color: #a9967d; }}
.cf-line {{
  flex: 1 1 28px;
  min-width: 18px;
  height: 1.5px;
  background: var(--cf-line-soft);
}}
.cf-line.done {{ background: var(--cf-leaf); opacity: 0.75; }}

/* --------------------------------------------------------- section cards */
[class*="st-key-cf_sec_"] {{
  background: linear-gradient(180deg, #fffdf7, #fdf7ea);
  border: 1px solid var(--cf-line-soft);
  border-radius: 16px;
  padding: 1rem 1.2rem 1.15rem;
  margin-bottom: 0.9rem;
  box-shadow: 0 6px 18px rgba(90, 64, 36, 0.05);
}}
.cf-sec-head {{
  display: flex;
  gap: 0.7rem;
  align-items: flex-start;
  margin-bottom: 0.75rem;
}}
.cf-num {{
  width: 29px;
  height: 29px;
  flex: 0 0 auto;
  margin-top: 0.18rem;
  border-radius: 50%;
  display: grid;
  place-items: center;
  background: #f1e4c9;
  border: 1px solid var(--cf-line);
  color: var(--cf-wood);
  font-size: 0.9rem;
  font-weight: 600;
}}
.cf-sec-head h3 {{
  margin: 0;
  font-size: 1.18rem;
  line-height: 1.2;
}}
.cf-sec-head p {{
  margin: 0.12rem 0 0;
  font-size: 0.88rem;
  color: var(--cf-muted);
  line-height: 1.35;
}}

/* ------------------------------------------------------------ style cards */
[class*="st-key-cf_style_"] {{
  background: #fffdf7;
  border: 1px solid var(--cf-line-soft);
  border-radius: 12px;
  padding: 0.3rem 0.7rem 0.4rem;
  margin-bottom: 0.5rem;
  cursor: pointer;
  transition: border-color 0.16s ease, box-shadow 0.16s ease;
}}
[class*="st-key-cf_style_"] [data-testid="stCheckbox"] label,
[class*="st-key-cf_style_"] .cf-style-source {{
  cursor: pointer;
}}
[class*="st-key-cf_style_"]:hover {{
  border-color: var(--cf-gold-soft);
  box-shadow: 0 8px 18px rgba(90, 64, 36, 0.1);
}}
[class*="st-key-cf_style_"]:has(input:checked) {{
  border-color: var(--cf-leaf);
  background: #fbfdf4;
  box-shadow: 0 0 0 2px rgba(110, 139, 79, 0.16);
}}
[class*="st-key-cf_style_"] [data-testid="stCheckbox"] p {{
  font-size: 0.95rem;
  font-weight: 500;
}}

.cf-chips {{ display: flex; flex-wrap: wrap; gap: 0.35rem; margin-top: 0.7rem; }}
.cf-chip {{
  font-size: 0.78rem;
  padding: 0.16rem 0.6rem;
  border-radius: 999px;
  border: 1px solid var(--cf-line);
  background: #f7eedc;
  color: var(--cf-ink-soft);
}}
.cf-swatch {{
  display: inline-block;
  width: 22px;
  height: 22px;
  border-radius: 6px;
  border: 1px solid rgba(63, 47, 35, 0.28);
  margin: 0 4px 4px 0;
  vertical-align: middle;
}}

/* ------------------------------------------------------------ form/inputs */
[data-testid="stWidgetLabel"] p {{
  font-size: 0.93rem;
  font-weight: 600;
  color: var(--cf-ink);
}}
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input,
[data-testid="stTextArea"] textarea {{
  background: #fffdf8 !important;
  color: var(--cf-ink) !important;
  border: 1px solid var(--cf-line) !important;
  border-radius: 11px !important;
  padding: 0.5rem 0.7rem !important;
  box-shadow: inset 0 1px 2px rgba(90, 64, 36, 0.04);
}}
[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus,
[data-testid="stTextArea"] textarea:focus {{
  border-color: var(--cf-leaf) !important;
  box-shadow: 0 0 0 3px rgba(110, 139, 79, 0.14);
}}
[data-testid="stSelectbox"] [data-baseweb="select"] > div,
[data-testid="stMultiSelect"] [data-baseweb="select"] > div {{
  background: #fffdf8 !important;
  border: 1px solid var(--cf-line) !important;
  border-radius: 11px !important;
  min-height: 42px;
}}
[data-baseweb="popover"], [data-baseweb="menu"] {{
  background: #fffbf2 !important;
}}
[data-baseweb="menu"] li:hover {{
  background: #f3e9d2 !important;
}}
[data-testid="stFileUploaderDropzone"] {{
  background: rgba(255, 253, 247, 0.7);
  border: 1.5px dashed var(--cf-line);
  border-radius: 14px;
}}
[data-testid="stFileUploaderDropzone"] button {{
  border-radius: 999px;
  border: 1px solid var(--cf-line);
  background: #fffaf0;
  color: var(--cf-ink);
}}
[data-testid="stRadio"] > div[role="radiogroup"] {{ gap: 0.4rem; }}
[data-testid="stRadio"] label:has(input:checked) {{
  background: #eef4e2;
  border: 1px solid #cbdcb4;
  border-radius: 999px;
}}
[data-testid="stRadio"] label {{
  padding: 0.25rem 0.75rem;
  border-radius: 999px;
}}
[data-testid="stCheckbox"] label p {{ font-weight: 500; }}

/* --------------------------------------------------------------- buttons */
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {{
  border-radius: 999px;
  border: 1px solid var(--cf-line);
  background: #fffaf0;
  color: var(--cf-ink);
  font-weight: 500;
  padding: 0.46rem 1.05rem;
  box-shadow: 0 1px 0 rgba(255, 255, 255, 0.8) inset;
  transition: transform 0.15s ease, box-shadow 0.15s ease, border-color 0.15s ease;
}}
.stApp .stButton > button p,
.stApp .stDownloadButton > button p,
.stApp .stFormSubmitButton > button p {{
  color: inherit;
}}
.stButton > button:hover, .stDownloadButton > button:hover,
.stFormSubmitButton > button:hover {{
  border-color: var(--cf-gold-soft);
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(90, 64, 36, 0.12);
}}
.stButton > button[kind="primary"],
.stDownloadButton > button[kind="primary"],
.stFormSubmitButton > button[kind="primary"] {{
  min-height: 3.15rem;
  padding: 0.62rem 1.7rem;
  border-radius: 14px;
  font-size: 1.04rem;
  background: linear-gradient(180deg, #7d9b58, #5f7a43);
  border-color: #4f6836;
  color: #fdf9ee;
  font-weight: 600;
  box-shadow: 0 8px 22px rgba(79, 104, 54, 0.26);
}}
.stButton > button[kind="primary"]:hover,
.stDownloadButton > button[kind="primary"]:hover,
.stFormSubmitButton > button[kind="primary"]:hover {{
  background: linear-gradient(180deg, #88a662, #68844a);
  border-color: #465f2e;
  color: #fffdf5;
}}
div[class*="st-key-"][class*="-approve"] button {{
  min-height: 3.15rem;
  border-radius: 14px;
  font-size: 1.02rem;
  background: linear-gradient(180deg, #7d9b58, #5f7a43);
  border-color: #4f6836;
  color: #fdf9ee;
  font-weight: 600;
}}
div[class*="st-key-"][class*="-revise"] button {{
  min-height: 3.15rem;
  border-radius: 14px;
  font-size: 1.02rem;
  background: #fffaf0;
  border-color: #c8a877;
  color: #6b4a2f;
}}
.st-key-cf_new_actions button {{
  min-height: 3.15rem;
  border-radius: 14px;
  font-size: 1.02rem;
}}
div[class*="st-key-"][class*="-revise"] button:hover {{
  background: #fdf3df;
}}
.st-key-cf_back_projects button, .st-key-cf_new_back button {{
  background: transparent;
  border: none;
  box-shadow: none;
  padding: 0 0 0.35rem;
  color: var(--cf-ink-soft);
  font-size: 0.92rem;
  justify-content: flex-start;
}}
.st-key-cf_back_projects button:hover, .st-key-cf_new_back button:hover {{
  color: var(--cf-wood);
  background: transparent;
  transform: none;
  box-shadow: none;
  border: none;
}}

/* --------------------------------------------------------------- widgets */
[data-testid="stExpander"] details {{
  background: #fffdf7;
  border: 1px solid var(--cf-line-soft);
  border-radius: 14px;
}}
[data-testid="stExpander"] summary {{
  padding: 0.72rem 0.95rem;
  font-weight: 600;
}}
[data-testid="stTabs"] [data-baseweb="tab-list"] {{
  gap: 0.3rem;
  border-bottom: 1px solid var(--cf-line-soft);
}}
[data-testid="stTabs"] [data-baseweb="tab"] {{
  padding: 0.45rem 0.9rem;
  border-radius: 10px 10px 0 0;
  font-weight: 500;
}}
[data-testid="stTabs"] [aria-selected="true"] {{
  background: #fffaf0;
}}
[data-testid="stAlert"] {{
  border-radius: 14px;
  border: 1px solid var(--cf-line) !important;
  background-color: #fbf6ea !important;
  color: var(--cf-ink);
}}
[data-testid="stAlert"] * {{
  background-color: transparent !important;
}}
[data-testid="stProgress"] div[role="progressbar"] > div {{
  background: linear-gradient(90deg, #7d9b58, #5f7a43) !important;
  border-radius: 999px;
}}
[data-testid="stProgress"] div[role="progressbar"] {{
  background: #eadcc2 !important;
  border-radius: 999px;
}}
[data-testid="stTable"] table {{
  border-collapse: separate;
  border-spacing: 0;
  border: 1px solid var(--cf-line-soft);
  border-radius: 12px;
  overflow: hidden;
}}
[data-testid="stTable"] thead th {{
  background: #f6ecd8;
  color: var(--cf-ink);
  font-weight: 600;
  border-bottom: 1px solid var(--cf-line);
  text-transform: capitalize;
}}
[data-testid="stTable"] td {{
  vertical-align: top;
}}
[data-testid="stTable"] td, [data-testid="stTable"] th {{
  border-color: var(--cf-line-soft);
}}
[data-testid="stImage"] img {{
  border-radius: 10px;
}}

/* ----------------------------------------------------------- demo ribbon */
.cf-demo-ribbon {{
  display: flex;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 0.9rem;
  padding: 0.48rem 0.85rem;
  border-radius: 12px;
  border: 1px solid rgba(193, 146, 69, 0.35);
  background: linear-gradient(90deg, rgba(193, 146, 69, 0.16), rgba(193, 146, 69, 0.05));
  color: #7c5a24;
  font-size: 0.88rem;
}}
.cf-demo-ribbon b {{ font-weight: 600; }}

/* ------------------------------------------------------------- responsive */
@media (max-width: 900px) {{
  [data-testid="stMainBlockContainer"], .block-container {{
    border-radius: 0;
    border-left: none;
    border-right: none;
    margin: 0;
    padding: 1.3rem 1rem 2rem;
    box-shadow: none;
  }}
  .cf-project-title {{ font-size: 1.9rem; }}
  .cf-page-title {{ font-size: 2rem; }}
  .cf-step-note {{ display: none; }}
  .cf-title-row {{ flex-direction: column; }}
  .st-key-cf_new_grid [data-testid="stHorizontalBlock"],
  .st-key-cf_more_grid [data-testid="stHorizontalBlock"],
  .st-key-cf_projects_grid [data-testid="stHorizontalBlock"],
  .st-key-cf_topbar [data-testid="stHorizontalBlock"] {{
    flex-direction: column;
  }}
  .st-key-cf_new_grid [data-testid="stColumn"],
  .st-key-cf_more_grid [data-testid="stColumn"],
  .st-key-cf_projects_grid [data-testid="stColumn"],
  .st-key-cf_topbar [data-testid="stColumn"] {{
    width: 100% !important;
    flex: 1 1 100% !important;
    min-width: 0 !important;
  }}
  .st-key-cf_top_projects button {{ justify-content: flex-start; }}
  .cf-mode-wrap {{ justify-content: flex-start; }}
}}
@media (max-width: 640px) {{
  .cf-stepper {{
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 0.45rem 0.9rem;
    align-items: start;
    margin-bottom: 1rem;
  }}
  .cf-line {{ display: none; }}
  .cf-step {{ padding: 0; }}
  [class*="st-key-cf_sec_"] [data-testid="stHorizontalBlock"] {{
    flex-direction: column;
  }}
  [class*="st-key-cf_sec_"] [data-testid="stColumn"] {{
    width: 100% !important;
    flex: 1 1 100% !important;
    min-width: 0 !important;
  }}
  .st-key-cf_new_actions [data-testid="stColumn"]:first-child {{
    display: none;
  }}
}}
@media (prefers-reduced-motion: reduce) {{
  * {{ transition: none !important; animation: none !important; }}
}}
"""


def inject_theme() -> None:
    """Apply the theme once per run. Safe to call on every rerun."""
    st.html(f"<style>{_CSS}</style>")
