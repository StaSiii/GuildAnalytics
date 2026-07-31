from config import (
    MAX_MEMBERS,
    MIN_LEVEL,
    MAX_LEVEL,
    MIN_QUEST,
    MAX_QUEST
)


# ==========================================================
# Helpers
# ==========================================================

def _is_int(value):
    """
    Sprawdza, czy wartość jest liczbą całkowitą,
    ale nie bool.
    """

    return isinstance(value, int) and not isinstance(value, bool)


def _is_string(value):
    return isinstance(value, str) and bool(value.strip())


# ==========================================================
# Member validation
# ==========================================================

def validate_member(member, index):

    if not isinstance(member, dict):

        raise ValueError(
            f"Member {index} is not an object"
        )

    # ------------------------------------------------------
    # Required fields
    # ------------------------------------------------------

    required = (
        "player_id",
        "level",
        "quest",
        "active",
        "name",
        "avatar_id",
        "friend_since",
        "rank_id",
        "online_status"
    )

    for field in required:

        if field not in member:

            raise ValueError(
                f"Member {index}: missing field '{field}'"
            )

    # ------------------------------------------------------
    # player_id
    # ------------------------------------------------------

    if not _is_int(member["player_id"]):

        raise ValueError(
            f"Member {index}: player_id must be an integer"
        )

    if member["player_id"] <= 0:

        raise ValueError(
            f"Member {index}: player_id must be greater than 0"
        )

    # ------------------------------------------------------
    # level
    # ------------------------------------------------------

    if not _is_int(member["level"]):

        raise ValueError(
            f"Member {index}: level must be an integer"
        )

    if not (
        MIN_LEVEL
        <= member["level"]
        <= MAX_LEVEL
    ):

        raise ValueError(
            f"Member {index}: level must be between "
            f"{MIN_LEVEL} and {MAX_LEVEL}"
        )

    # ------------------------------------------------------
    # quest
    # ------------------------------------------------------

    if not _is_int(member["quest"]):

        raise ValueError(
            f"Member {index}: quest must be an integer"
        )

    if not (
        MIN_QUEST
        <= member["quest"]
        <= MAX_QUEST
    ):

        raise ValueError(
            f"Member {index}: quest must be between "
            f"{MIN_QUEST} and {MAX_QUEST}"
        )

    # ------------------------------------------------------
    # active
    # ------------------------------------------------------

    if not isinstance(member["active"], bool):

        raise ValueError(
            f"Member {index}: active must be boolean"
        )

    # ------------------------------------------------------
    # name
    # ------------------------------------------------------

    if not _is_string(member["name"]):

        raise ValueError(
            f"Member {index}: name must be a non-empty string"
        )

    if len(member["name"]) > 100:

        raise ValueError(
            f"Member {index}: name is too long"
        )

    # ------------------------------------------------------
    # avatar_id
    # ------------------------------------------------------

    if not _is_int(member["avatar_id"]):

        raise ValueError(
            f"Member {index}: avatar_id must be an integer"
        )

    # ------------------------------------------------------
    # friend_since
    # ------------------------------------------------------

    if not _is_int(member["friend_since"]):

        raise ValueError(
            f"Member {index}: friend_since must be an integer"
        )

    if member["friend_since"] < 0:

        raise ValueError(
            f"Member {index}: friend_since cannot be negative"
        )

    # ------------------------------------------------------
    # rank_id
    # ------------------------------------------------------

    if not _is_int(member["rank_id"]):

        raise ValueError(
            f"Member {index}: rank_id must be an integer"
        )

    # ------------------------------------------------------
    # online_status
    # ------------------------------------------------------

    if not isinstance(member["active"], bool):

        raise ValueError(
            f"Member {index}: online_status must be boolean"
        )


# ==========================================================
# Report validation
# ==========================================================

def validate_report(report):

    if not isinstance(report, dict):

        raise ValueError(
            "JSON must be an object"
        )

    # ======================================================
    # Required report fields
    # ======================================================

    required = (
        "client_version",
        "timestamp",
        "guild_id",
        "guild_name",
        "guild_tag",
        "guild_size",
        "guild_startdate",
        "sender",
        "members"
    )

    for field in required:

        if field not in report:

            raise ValueError(
                f"Missing field '{field}'"
            )

    # ======================================================
    # client_version
    # ======================================================

    if not _is_string(report["client_version"]):

        raise ValueError(
            "client_version must be a non-empty string"
        )

    if len(report["client_version"]) > 50:

        raise ValueError(
            "client_version is too long"
        )

    # ======================================================
    # timestamp
    # ======================================================

    if not _is_int(report["timestamp"]):

        raise ValueError(
            "timestamp must be an integer"
        )

    if report["timestamp"] <= 0:

        raise ValueError(
            "timestamp must be greater than 0"
        )

    # ======================================================
    # guild_id
    # ======================================================

    if not _is_int(report["guild_id"]):

        raise ValueError(
            "guild_id must be an integer"
        )

    if report["guild_id"] <= 0:

        raise ValueError(
            "guild_id must be greater than 0"
        )

    # ======================================================
    # guild_name
    # ======================================================

    if not _is_string(report["guild_name"]):

        raise ValueError(
            "guild_name must be a non-empty string"
        )

    if len(report["guild_name"]) > 200:

        raise ValueError(
            "guild_name is too long"
        )

    # ======================================================
    # guild_tag
    # ======================================================

    if not _is_string(report["guild_tag"]):

        raise ValueError(
            "guild_tag must be a non-empty string"
        )

    if len(report["guild_tag"]) > 50:

        raise ValueError(
            "guild_tag is too long"
        )

    # ======================================================
    # guild_size
    # ======================================================

    if not _is_int(report["guild_size"]):

        raise ValueError(
            "guild_size must be an integer"
        )

    if not (
        0
        <= report["guild_size"]
        <= MAX_MEMBERS
    ):

        raise ValueError(
            f"guild_size must be between 0 and {MAX_MEMBERS}"
        )

    # ======================================================
    # guild_startdate
    # ======================================================

    if not _is_int(report["guild_startdate"]):

        raise ValueError(
            "guild_startdate must be an integer"
        )

    if report["guild_startdate"] <= 0:

        raise ValueError(
            "guild_startdate must be greater than 0"
        )

    # ======================================================
    # sender
    # ======================================================

    if not _is_string(report["sender"]):

        raise ValueError(
            "sender must be a non-empty string"
        )

    if len(report["sender"]) > 100:

        raise ValueError(
            "sender is too long"
        )

    # ======================================================
    # members
    # ======================================================

    if not isinstance(report["members"], list):

        raise ValueError(
            "members must be a list"
        )

    if len(report["members"]) > MAX_MEMBERS:

        raise ValueError(
            f"Too many members. Maximum is {MAX_MEMBERS}"
        )

    # ======================================================
    # Validate each member
    # ======================================================

    player_ids = set()

    for index, member in enumerate(
        report["members"],
        start=1
    ):

        validate_member(
            member,
            index
        )

        player_id = member["player_id"]

        if player_id in player_ids:

            raise ValueError(
                f"Duplicate player_id: {player_id}"
            )

        player_ids.add(player_id)

    return True