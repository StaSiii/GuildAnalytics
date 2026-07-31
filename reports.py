import sqlite3

from config import DB_NAME


# ==========================================================
# Connection
# ==========================================================

def get_connection():

    conn = sqlite3.connect(DB_NAME)

    conn.execute(
        "PRAGMA foreign_keys = ON"
    )

    conn.row_factory = sqlite3.Row

    return conn


# ==========================================================
# Helpers
# ==========================================================

def row_to_dict(row):

    if row is None:
        return None

    return dict(row)


def rows_to_dicts(rows):

    return [
        dict(row)
        for row in rows
    ]


# ==========================================================
# Reports
# ==========================================================

def get_report(report_id):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                report_id,
                timestamp,
                sender,
                guild_id,
                guild_name,
                guild_tag,
                guild_size,
                guild_startdate,
                report_hash,
                status,
                notes
            FROM reports
            WHERE report_id = ?
        """, (
            report_id,
        ))

        row = cur.fetchone()

        return row_to_dict(row)

    finally:

        conn.close()


def get_reports(
    guild_id=None,
    limit=100,
    offset=0
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        if guild_id is None:

            cur.execute("""
                SELECT
                    report_id,
                    timestamp,
                    sender,
                    guild_id,
                    guild_name,
                    guild_tag,
                    guild_size,
                    guild_startdate,
                    report_hash,
                    status,
                    notes
                FROM reports
                ORDER BY timestamp DESC
                LIMIT ?
                OFFSET ?
            """, (
                limit,
                offset
            ))

        else:

            cur.execute("""
                SELECT
                    report_id,
                    timestamp,
                    sender,
                    guild_id,
                    guild_name,
                    guild_tag,
                    guild_size,
                    guild_startdate,
                    report_hash,
                    status,
                    notes
                FROM reports
                WHERE guild_id = ?
                ORDER BY timestamp DESC
                LIMIT ?
                OFFSET ?
            """, (
                guild_id,
                limit,
                offset
            ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Latest report
# ==========================================================

def get_latest_report(
    guild_id=None
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        if guild_id is None:

            cur.execute("""
                SELECT
                    report_id,
                    timestamp,
                    sender,
                    guild_id,
                    guild_name,
                    guild_tag,
                    guild_size,
                    guild_startdate,
                    report_hash,
                    status,
                    notes
                FROM reports
                ORDER BY timestamp DESC
                LIMIT 1
            """)

        else:

            cur.execute("""
                SELECT
                    report_id,
                    timestamp,
                    sender,
                    guild_id,
                    guild_name,
                    guild_tag,
                    guild_size,
                    guild_startdate,
                    report_hash,
                    status,
                    notes
                FROM reports
                WHERE guild_id = ?
                ORDER BY timestamp DESC
                LIMIT 1
            """, (
                guild_id,
            ))

        row = cur.fetchone()

        return row_to_dict(row)

    finally:

        conn.close()


# ==========================================================
# Members of a report
# ==========================================================

def get_report_members(report_id):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                report_id,
                player_id,
                name,
                level,
                quest,
                active,
                avatar_id,
                friend_since,
                rank_id,
                online_status
            FROM members
            WHERE report_id = ?
            ORDER BY name COLLATE NOCASE ASC
        """, (
            report_id,
        ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Complete report
# ==========================================================

def get_complete_report(report_id):

    report = get_report(
        report_id
    )

    if report is None:

        return None

    report["members"] = get_report_members(
        report_id
    )

    return report


# ==========================================================
# Player history
# ==========================================================

def get_player_history(
    player_id,
    guild_id=None,
    limit=100,
    offset=0
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        if guild_id is None:

            cur.execute("""
                SELECT
                    m.report_id,
                    m.player_id,
                    m.name,
                    m.level,
                    m.quest,
                    m.active,
                    m.avatar_id,
                    m.friend_since,
                    m.rank_id,
                    m.online_status,

                    r.timestamp,
                    r.guild_id,
                    r.guild_name,
                    r.guild_tag

                FROM members m

                INNER JOIN reports r
                    ON r.report_id = m.report_id

                WHERE m.player_id = ?

                ORDER BY r.timestamp DESC

                LIMIT ?
                OFFSET ?
            """, (
                player_id,
                limit,
                offset
            ))

        else:

            cur.execute("""
                SELECT
                    m.report_id,
                    m.player_id,
                    m.name,
                    m.level,
                    m.quest,
                    m.active,
                    m.avatar_id,
                    m.friend_since,
                    m.rank_id,
                    m.online_status,

                    r.timestamp,
                    r.guild_id,
                    r.guild_name,
                    r.guild_tag

                FROM members m

                INNER JOIN reports r
                    ON r.report_id = m.report_id

                WHERE
                    m.player_id = ?
                    AND r.guild_id = ?

                ORDER BY r.timestamp DESC

                LIMIT ?
                OFFSET ?
            """, (
                player_id,
                guild_id,
                limit,
                offset
            ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Latest member state
# ==========================================================

def get_latest_member_state(
    player_id,
    guild_id=None
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        if guild_id is None:

            cur.execute("""
                SELECT
                    m.report_id,
                    m.player_id,
                    m.name,
                    m.level,
                    m.quest,
                    m.active,
                    m.avatar_id,
                    m.friend_since,
                    m.rank_id,
                    m.online_status,

                    r.timestamp,
                    r.guild_id,
                    r.guild_name,
                    r.guild_tag

                FROM members m

                INNER JOIN reports r
                    ON r.report_id = m.report_id

                WHERE m.player_id = ?

                ORDER BY r.timestamp DESC

                LIMIT 1
            """, (
                player_id,
            ))

        else:

            cur.execute("""
                SELECT
                    m.report_id,
                    m.player_id,
                    m.name,
                    m.level,
                    m.quest,
                    m.active,
                    m.avatar_id,
                    m.friend_since,
                    m.rank_id,
                    m.online_status,

                    r.timestamp,
                    r.guild_id,
                    r.guild_name,
                    r.guild_tag

                FROM members m

                INNER JOIN reports r
                    ON r.report_id = m.report_id

                WHERE
                    m.player_id = ?
                    AND r.guild_id = ?

                ORDER BY r.timestamp DESC

                LIMIT 1
            """, (
                player_id,
                guild_id
            ))

        row = cur.fetchone()

        return row_to_dict(row)

    finally:

        conn.close()


# ==========================================================
# Activity statistics
# ==========================================================

def get_activity_stats(
    report_id
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT

                COUNT(*) AS total_members,

                SUM(
                    CASE
                        WHEN active = 1
                        THEN 1
                        ELSE 0
                    END
                ) AS active_members,

                SUM(
                    CASE
                        WHEN active = 1
                             AND quest = 1
                        THEN 1
                        ELSE 0
                    END
                ) AS active_without_quest,

                SUM(
                    CASE
                        WHEN active = 1
                             AND quest = 3
                        THEN 1
                        ELSE 0
                    END
                ) AS active_with_quest,

                SUM(
                    CASE
                        WHEN active = 0
                        THEN 1
                        ELSE 0
                    END
                ) AS inactive_members

            FROM members

            WHERE report_id = ?
        """, (
            report_id,
        ))

        row = cur.fetchone()

        return row_to_dict(row)

    finally:

        conn.close()


# ==========================================================
# Active players
# ==========================================================

def get_active_players(
    report_id
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                player_id,
                name,
                level,
                quest,
                active,
                avatar_id,
                friend_since,
                rank_id,
                online_status
            FROM members

            WHERE
                report_id = ?
                AND active = 1

            ORDER BY name COLLATE NOCASE ASC
        """, (
            report_id,
        ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Active players without quest
# ==========================================================

def get_active_without_quest(
    report_id
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                player_id,
                name,
                level,
                quest,
                active,
                avatar_id,
                friend_since,
                rank_id,
                online_status
            FROM members

            WHERE
                report_id = ?
                AND active = 1
                AND quest = 1

            ORDER BY name COLLATE NOCASE ASC
        """, (
            report_id,
        ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Active players with quest
# ==========================================================

def get_active_with_quest(
    report_id
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                player_id,
                name,
                level,
                quest,
                active,
                avatar_id,
                friend_since,
                rank_id,
                online_status
            FROM members

            WHERE
                report_id = ?
                AND active = 1
                AND quest = 3

            ORDER BY quest DESC,
                     name COLLATE NOCASE ASC
        """, (
            report_id,
        ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Inactive players
# ==========================================================

def get_inactive_players(
    report_id
):

    conn = get_connection()

    try:

        cur = conn.cursor()

        cur.execute("""
            SELECT
                player_id,
                name,
                level,
                quest,
                active,
                avatar_id,
                friend_since,
                rank_id,
                online_status
            FROM members

            WHERE
                report_id = ?
                AND active = 0

            ORDER BY name COLLATE NOCASE ASC
        """, (
            report_id,
        ))

        rows = cur.fetchall()

        return rows_to_dicts(rows)

    finally:

        conn.close()


# ==========================================================
# Delete report
# ==========================================================

def delete_report(
    report_id
):

    conn = get_connection()

    try:

        with conn:

            cur = conn.cursor()

            cur.execute("""
                DELETE FROM reports
                WHERE report_id = ?
            """, (
                report_id,
            ))

            return cur.rowcount > 0

    finally:

        conn.close()


# ==========================================================
# Delete reports older than timestamp
# ==========================================================

def delete_reports_before(
    timestamp
):

    conn = get_connection()

    try:

        with conn:

            cur = conn.cursor()

            cur.execute("""
                DELETE FROM reports
                WHERE timestamp < ?
            """, (
                timestamp,
            ))

            return cur.rowcount

    finally:

        conn.close()