"""
Guild Analytics
routes.py

Centralna konfiguracja routingu aplikacji.
"""


# ============================================================
# Routes
# ============================================================

ROUTES = (

    {
        "endpoint": "dashboard",
        "path": "/",
        "template": "dashboard.html",
    },

    {
        "endpoint": "members",
        "path": "/members",
        "template": "members.html",
    },

    {
        "endpoint": "reports",
        "path": "/reports",
        "template": "reports.html",
    },

    {
        "endpoint": "statistics",
        "path": "/statistics",
        "template": "statistics.html",
    },

    {
        "endpoint": "settings",
        "path": "/settings",
        "template": "settings.html",
    },

)


#chwilowe do testow
members = [
    {
        "name": "Player1",
        "level": 80,
        "quest": True,
    },
    {
        "name": "Player2",
        "level": 74,
        "quest": False,
    },
]