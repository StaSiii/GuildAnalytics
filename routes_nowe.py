"""
Guild Analytics
Application Routes

Routing aplikacji Flask.

Plik nie zawiera logiki biznesowej.
Nie wykonuje zapytań SQL.
Wyłącznie pobiera dane z serwisów i renderuje szablony.
"""

from flask import Blueprint
from flask import render_template

import reports


bp = Blueprint(
    "main",
    __name__,
)


# ==========================================================
# Dashboard
# ==========================================================

@bp.route("/")
def dashboard():

    latest_report = reports.get_latest_report()

    return render_template(
        "dashboard.html",
        latest_report=latest_report,
    )


# ==========================================================
# Members
# ==========================================================

@bp.route("/members")
def members():

    latest_report = reports.get_latest_report()

    if latest_report is None:

        members = []

    else:

        members = reports.get_report_members(
            latest_report["report_id"]
        )

    return render_template(
        "members.html",
        latest_report=latest_report,
        members=members,
    )


# ==========================================================
# Reports
# ==========================================================

@bp.route("/reports")
def reports_page():

    report_list = reports.get_reports()

    return render_template(
        "reports.html",
        reports=report_list,
    )


# ==========================================================
# Statistics
# ==========================================================

@bp.route("/statistics")
def statistics():

    latest_report = reports.get_latest_report()

    stats = reports.get_activity_stats()

    return render_template(
        "statistics.html",
        latest_report=latest_report,
        stats=stats,
    )


# ==========================================================
# Settings
# ==========================================================

@bp.route("/settings")
def settings():

    return render_template(
        "settings.html",
    )