"""
Guild Analytics
ui.py

Centralna konfiguracja interfejsu użytkownika.
"""


# ============================================================
# Application
# ============================================================

APP_NAME = "Guild Analytics"

APP_VERSION = "1.0.0"

APP_DESCRIPTION = "Guild activity analysis"


# ============================================================
# Theme
# ============================================================

DEFAULT_THEME = "dark"

AVAILABLE_THEMES = (
    "dark",
    "light",
)


# ============================================================
# Sidebar Navigation
# ============================================================

SIDEBAR = (

    {
        "endpoint": "dashboard",
        "icon": "house",
        "title": "Dashboard",
    },

    {
        "endpoint": "members",
        "icon": "users",
        "title": "Członkowie",
    },

    {
        "endpoint": "reports",
        "icon": "file-lines",
        "title": "Raporty",
    },

    {
        "endpoint": "statistics",
        "icon": "chart-line",
        "title": "Statystyki",
    },

    {
        "endpoint": "settings",
        "icon": "gear",
        "title": "Ustawienia",
    },

)


# ============================================================
# Footer
# ============================================================

FOOTER = {

    "left": APP_NAME,

    "right": f"v{APP_VERSION}",

}


# ============================================================
# Global UI
# ============================================================

UI = {

    "name": APP_NAME,

    "version": APP_VERSION,

    "description": APP_DESCRIPTION,

    "theme": DEFAULT_THEME,

    "themes": AVAILABLE_THEMES,

    "sidebar": SIDEBAR,

    "footer": FOOTER,

}