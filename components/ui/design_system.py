import streamlit as st

from components.ui.design_tokens import DENSITY_TOKENS, THEME_TOKENS


def apply_design_system(theme: str = "dark", density: str = "comfortable") -> None:
    tokens = THEME_TOKENS.get(theme, THEME_TOKENS["dark"])
    spacing = DENSITY_TOKENS.get(density, DENSITY_TOKENS["comfortable"])

    st.set_page_config(
        page_title="CognitoLink - Synapse Forge",
        page_icon="✨",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    css = f"""
    <style>
    :root {{
        --bg: {tokens['bg']};
        --bg-soft: {tokens['bg_soft']};
        --panel: {tokens['panel']};
        --panel-soft: {tokens['panel_soft']};
        --text: {tokens['text']};
        --text-soft: {tokens['text_soft']};
        --border: {tokens['border']};
        --accent: {tokens['accent']};
        --accent-hover: {tokens['accent_hover']};
        --card-padding: {spacing['card_padding']};
        --app-gap: {spacing['gap']};
    }}

    html, body, [class*="css"] {{
        font-family: "Inter", "Manrope", "Segoe UI", sans-serif;
    }}

    .stApp {{
        background:
            radial-gradient(circle at 4% 0%, rgba(0,184,217,0.20), transparent 26%),
            radial-gradient(circle at 95% 6%, rgba(0,120,255,0.14), transparent 24%),
            linear-gradient(180deg, #070D18 0%, var(--bg) 48%, #0A1322 100%);
        color: var(--text);
    }}

    [data-testid="stAppViewContainer"] > .main {{
        background: transparent;
    }}

    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, var(--bg-soft), var(--panel));
        border-right: 1px solid var(--border);
    }}

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {{
        color: var(--text-soft) !important;
    }}

    h1, h2, h3, h4, h5 {{
        color: var(--text) !important;
        letter-spacing: -0.01em;
    }}

    [data-testid="stMetric"] {{
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: var(--card-padding);
        box-shadow: 0 12px 28px rgba(2, 8, 23, 0.22);
    }}

    [data-testid="stMetricLabel"] p {{
        color: var(--text-soft) !important;
    }}

    [data-testid="stMetricValue"] {{
        color: var(--text) !important;
    }}

    .stButton > button {{
        border-radius: 10px;
        border: 1px solid var(--border);
        min-height: 40px;
        padding: 0.45rem 0.95rem;
        font-weight: 600;
        transition: all .2s ease;
    }}

    .stButton > button[kind="primary"] {{
        background: var(--accent) !important;
        color: #fff !important;
        border-color: var(--accent) !important;
    }}

    .stButton > button[kind="primary"]:hover {{
        background: var(--accent-hover) !important;
        border-color: var(--accent-hover) !important;
        transform: translateY(-1px);
    }}

    .stTextInput input, .stTextArea textarea, .stSelectbox select, .stNumberInput input {{
        border-radius: 10px !important;
        background: var(--panel-soft) !important;
        color: var(--text) !important;
        border: 1px solid var(--border) !important;
    }}

    .stTabs [data-baseweb="tab"] {{
        border-radius: 10px;
        border: 1px solid var(--border);
        background: var(--panel-soft);
        color: var(--text-soft);
        font-weight: 600;
    }}

    .stTabs [aria-selected="true"] {{
        background: var(--accent) !important;
        color: white !important;
        border-color: var(--accent) !important;
    }}

    .block-container {{
        padding-top: 1rem;
        padding-bottom: 2rem;
        max-width: 1450px;
    }}

    .sf-card {{
        background: linear-gradient(165deg, var(--panel), var(--panel-soft));
        border: 1px solid var(--border);
        border-radius: 16px;
        padding: var(--card-padding);
        box-shadow: 0 14px 32px rgba(2, 8, 23, 0.2);
    }}

    .sf-muted {{ color: var(--text-soft); }}

    .sf-topbar {{
        position: sticky;
        top: 0;
        z-index: 50;
        margin-bottom: 1rem;
        background: rgba(8, 14, 26, 0.78);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: .9rem 1rem;
        backdrop-filter: blur(8px);
        box-shadow: 0 8px 24px rgba(0, 10, 30, 0.25);
    }}

    .sf-chip {{
        border: 1px solid var(--border);
        border-radius: 999px;
        padding: .2rem .6rem;
        font-size: .78rem;
        color: var(--text-soft);
        background: var(--panel-soft);
    }}

    @media (max-width: 768px) {{
      .sf-topbar {{ padding: .7rem; }}
      .block-container {{ padding-left: .7rem; padding-right: .7rem; }}
    }}
    </style>
    """
    st.markdown(css, unsafe_allow_html=True)


def card(title: str, subtitle: str = ""):
    st.markdown(
        f"<div class='sf-card'><h4>{title}</h4><p class='sf-muted'>{subtitle}</p></div>",
        unsafe_allow_html=True,
    )
