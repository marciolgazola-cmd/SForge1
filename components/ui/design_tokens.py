"""Tailwind-like design tokens for Streamlit UI."""

THEME_TOKENS = {
    "dark": {
        "bg": "#080E1A",
        "bg_soft": "#0E1728",
        "panel": "#111C2E",
        "panel_soft": "#16263F",
        "text": "#E6ECF5",
        "text_soft": "#95A3B8",
        "border": "#1E3551",
        "accent": "#0098D8",
        "accent_hover": "#00B7D9",
        "success": "#20B876",
        "warning": "#D9A441",
        "danger": "#D85B5B",
    },
    "light": {
        "bg": "#EEF4FA",
        "bg_soft": "#DDE8F5",
        "panel": "#FFFFFF",
        "panel_soft": "#F3F8FE",
        "text": "#0F172A",
        "text_soft": "#465A72",
        "border": "#B7CADF",
        "accent": "#007DB5",
        "accent_hover": "#0098D8",
        "success": "#16A34A",
        "warning": "#B7791F",
        "danger": "#C53030",
    },
}

DENSITY_TOKENS = {
    "compact": {"card_padding": "12px", "gap": "12px"},
    "comfortable": {"card_padding": "18px", "gap": "18px"},
    "spacious": {"card_padding": "24px", "gap": "24px"},
}
