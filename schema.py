import sqlite3

from config import DB_NAME


def init_database():

    conn = sqlite3.connect(DB_NAME)

    # Enable foreign key support
    conn.execute("PRAGMA foreign_keys = ON")

    cur = conn.cursor()

    # ==========================================================
    # Reports
    # ==========================================================

    cur.execute("""
        CREATE TABLE IF NOT EXISTS reports (

            report_id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp INTEGER NOT NULL,
            sender TEXT NOT NULL,

            guild_id INTEGER NOT NULL,
            guild_name TEXT NOT NULL,
            guild_tag TEXT NOT NULL,
            guild_size INTEGER NOT NULL,
            guild_startdate INTEGER NOT NULL,

            report_hash TEXT NOT NULL UNIQUE,

            status INTEGER NOT NULL DEFAULT 0,
            notes TEXT DEFAULT NULL

        )
    """)

    # ==========================================================
    # Members
    # ==========================================================

    cur.execute("""
        CREATE TABLE IF NOT EXISTS members (

            report_id INTEGER NOT NULL,

            player_id INTEGER NOT NULL,
            name TEXT NOT NULL,

            level INTEGER NOT NULL,
            quest INTEGER NOT NULL,
            active INTEGER NOT NULL,

            avatar_id INTEGER,
            friend_since INTEGER,
            rank_id INTEGER,
            online_status INTEGER,

            PRIMARY KEY (report_id, player_id),

            FOREIGN KEY (report_id)
                REFERENCES reports(report_id)
                ON DELETE CASCADE

        )
    """)

    # ==========================================================
    # Indexes - reports
    # ==========================================================

    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_reports_timestamp
        ON reports(timestamp)
    """)

    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_reports_guild_id
        ON reports(guild_id)
    """)

    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_reports_guild_tag
        ON reports(guild_tag)
    """)

    # ==========================================================
    # Indexes - members
    # ==========================================================

    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_members_player_id
        ON members(player_id)
    """)

    cur.execute("""
        CREATE INDEX IF NOT EXISTS idx_members_report_id
        ON members(report_id)
    """)

    conn.commit()

    conn.close()


# ==========================================================
# Run directly
# ==========================================================

if __name__ == "__main__":

    init_database()

    print("Database initialized successfully.")