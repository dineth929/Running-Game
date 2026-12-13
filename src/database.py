"""SQLite persistence layer for game state, levels, and backgrounds."""

import sqlite3
from src.paths import DATA_DIR

DB_PATH = DATA_DIR / "game_data.db"

_DEFAULT_PLAYER_STATE = {
    "runner": "Cat",
    "score": "0",
    "distance": "0",
    "bg_select": "1",
    "level_select": "1",
}

_DEFAULT_BACKGROUNDS = {
    1: "1",
    2: "0",
    3: "0",
    4: "0",
    5: "0",
}

_DEFAULT_LEVELS = {
    1: "1",
    2: "0",
    3: "0",
    4: "0",
    5: "0",
}

_connection: sqlite3.Connection | None = None


def get_connection() -> sqlite3.Connection:
    """Return the shared SQLite connection, initializing tables if needed."""
    global _connection
    if _connection is None:
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        _connection = sqlite3.connect(DB_PATH)
        _init_schema(_connection)
    return _connection


def _init_schema(conn: sqlite3.Connection) -> None:
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS player_state (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS backgrounds (
            bg_id INTEGER PRIMARY KEY,
            unlocked TEXT NOT NULL
        )
        """
    )
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS levels (
            level_id INTEGER PRIMARY KEY,
            unlocked TEXT NOT NULL
        )
        """
    )
    for key, value in _DEFAULT_PLAYER_STATE.items():
        conn.execute(
            "INSERT OR IGNORE INTO player_state (key, value) VALUES (?, ?)",
            (key, value),
        )
    for bg_id, unlocked in _DEFAULT_BACKGROUNDS.items():
        conn.execute(
            "INSERT OR IGNORE INTO backgrounds (bg_id, unlocked) VALUES (?, ?)",
            (bg_id, unlocked),
        )
    for level_id, unlocked in _DEFAULT_LEVELS.items():
        conn.execute(
            "INSERT OR IGNORE INTO levels (level_id, unlocked) VALUES (?, ?)",
            (level_id, unlocked),
        )
    conn.commit()


def get_state(key: str) -> str:
    """Read a player/selection state value as a string."""
    conn = get_connection()
    row = conn.execute(
        "SELECT value FROM player_state WHERE key = ?", (key,)
    ).fetchone()
    return str(row[0]) if row else _DEFAULT_PLAYER_STATE.get(key, "")


def set_state(key: str, value: object) -> None:
    """Persist a player/selection state value."""
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO player_state (key, value) VALUES (?, ?)
        ON CONFLICT(key) DO UPDATE SET value = excluded.value
        """,
        (key, str(value)),
    )
    conn.commit()


def get_background_unlock(bg_id: int | str) -> str:
    """Return '1' if the background is unlocked, else '0'."""
    conn = get_connection()
    row = conn.execute(
        "SELECT unlocked FROM backgrounds WHERE bg_id = ?", (int(bg_id),)
    ).fetchone()
    return str(row[0]) if row else "0"


def set_background_unlock(bg_id: int | str, unlocked: object) -> None:
    """Update the unlock status ('1' or '0') for a background."""
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO backgrounds (bg_id, unlocked) VALUES (?, ?)
        ON CONFLICT(bg_id) DO UPDATE SET unlocked = excluded.unlocked
        """,
        (int(bg_id), str(unlocked)),
    )
    conn.commit()


def get_level_unlock(level_id: int | str) -> str:
    """Return '1' if the level is unlocked, else '0'."""
    conn = get_connection()
    row = conn.execute(
        "SELECT unlocked FROM levels WHERE level_id = ?", (int(level_id),)
    ).fetchone()
    return str(row[0]) if row else "0"


def set_level_unlock(level_id: int | str, unlocked: object) -> None:
    """Update the unlock status ('1' or '0') for a level."""
    conn = get_connection()
    conn.execute(
        """
        INSERT INTO levels (level_id, unlocked) VALUES (?, ?)
        ON CONFLICT(level_id) DO UPDATE SET unlocked = excluded.unlocked
        """,
        (int(level_id), str(unlocked)),
    )
    conn.commit()
