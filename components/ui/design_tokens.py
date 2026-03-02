"""Tailwind-like design tokens for Streamlit UI."""

THEME_TOKENS = {
    "dark": {
        "bg": "#0B1220",
        "bg_soft": "#111B2E",
        "panel": "#121D30",
        "panel_soft": "#17243B",
        "text": "#E2E8F0",
        "text_soft": "#94A3B8",
        "border": "#22324C",
        "accent": "#3B82F6",
        "accent_hover": "#60A5FA",
        "success": "#22C55E",
        "warning": "#F59E0B",
        "danger": "#EF4444",
    },
    "light": {
        "bg": "#F1F5F9",
        "bg_soft": "#E2E8F0",
        "panel": "#FFFFFF",
        "panel_soft": "#F8FAFC",
        "text": "#0F172A",
        "text_soft": "#475569",
        "border": "#CBD5E1",
        "accent": "#2563EB",
        "accent_hover": "#1D4ED8",
        "success": "#16A34A",
        "warning": "#D97706",
        "danger": "#DC2626",
    },
}

DENSITY_TOKENS = {
    "compact": {"card_padding": "12px", "gap": "12px"},
    "comfortable": {"card_padding": "18px", "gap": "18px"},
    "spacious": {"card_padding": "24px", "gap": "24px"},
}
