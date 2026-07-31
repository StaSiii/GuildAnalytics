import hashlib
import json
import sqlite3

from config import (
    DB_NAME,
    SQLITE_JOURNAL_MODE,
    SQLITE_SYNCHRONOUS,
    REPORT_OK,
    REPORT_DUPLICATE
)


# ==========================================================
# Connection
# ==========================================================

def get_connection():

    conn = sqlite3.connect(
        DB_NAME,
        timeout=10
    )

    conn.execute(
        "PRAGMA foreign_keys = ON"
    )

    conn.execute(
        f"PRAGMA journal_mode={SQLITE_JOURNAL_MODE}"
    )

    conn.execute(
        f"PRAGMA synchronous={SQLITE_SYNCHRONOUS}"
    )

    return conn


# ==========================================================
# Report hash
# ==========================================================

def calculate_report_hash(report):

    members = sorted(
        report["members"],
        key=lambda member: member["player_id"]
    )

    hash_data = {
        "guild_id": report["guild_id"],
        "members": [
            [
                member["player_id"],
                member["level"],
                member["quest"],
                member["active"]
            ]
            for member in members
        ]
    }

    canonical_data = json.dumps(
        hash_data,
        ensure_ascii=False,
        separators=(",", ":")
    ).encode("utf-8")

    return hashlib.blake2b(
        canonical_data,
        digest_size=16
    ).hexdigest()


# ==========================================================
# Save report
# ==========================================================

def save_report(report):

    report_hash = calculate_report_hash(
        report
    )

    conn = get_connection()

    try:

        with conn:

            cur = conn.cursor()

            # ==================================================
            # Check duplicate
            # ==================================================

            cur.execute("""
                SELECT report_id
                FROM reports
                WHERE report_hash = ?
                LIMIT 1
            """, (
                report_hash,
            ))

            existing = cur.fetchone()

            if existing is not None:

                return {
                    "report_id": existing[0],
                    "duplicate": True
                }

            # ==================================================
            # Insert report
            # ==================================================

            cur.execute("""
                INSERT INTO reports
                (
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
                )
                VALUES
                (
                    ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                )
            """,
            (
                report["timestamp"],
                report["sender"],

                report["guild_id"],
                report["guild_name"],
                report["guild_tag"],
                report["guild_size"],
                report["guild_startdate"],

                report_hash,
                REPORT_OK,
                None
            ))

            report_id = cur.lastrowid

            # ==================================================
            # Prepare members
            # ==================================================

            members = []

            for member in report["members"]:

                members.append(
                    (
                        report_id,

                        member["player_id"],
                        member["name"],

                        member["level"],
                        member["quest"],
                        1 if member["active"] else 0,

                        member["avatar_id"],
                        member["friend_since"],
                        member["rank_id"],
                        member["online_status"]
                    )
                )

            # ==================================================
            # Insert members
            # ==================================================

            if members:

                cur.executemany("""
                    INSERT INTO members
                    (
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
                    )
                    VALUES
                    (
                        ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
                    )
                """, members)

        return {
            "report_id": report_id,
            "duplicate": False
        }

    finally:

        conn.close()