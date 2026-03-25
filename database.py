"""SQLite-backed event database with indexing."""

import json
import logging
import sqlite3
from datetime import datetime
from typing import Optional

from models import EventCategory, SeverityLevel, StoredEvent
from seed_data import get_seed_events

logger = logging.getLogger(__name__)


class EventDatabase:
    """Persistent event store with region/category indexing and text search."""

    def __init__(self, db_path: str = "events.db"):
        """
        Initialize database.

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = db_path
        self.conn = None
        self._init_database()

    def _init_database(self) -> None:
        """Create tables and indexes if they don't exist."""
        try:
            self.conn = sqlite3.connect(self.db_path, timeout=10.0)
        except sqlite3.OperationalError as e:
            logger.warning(f"Could not open {self.db_path}, using in-memory database: {e}")
            self.conn = sqlite3.connect(":memory:")

        self.conn.row_factory = sqlite3.Row
        cursor = self.conn.cursor()

        try:
            # Main events table
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS events (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    region TEXT NOT NULL,
                    timestamp INTEGER NOT NULL,
                    source_urls TEXT,
                    actors TEXT,
                    keywords TEXT,
                    created_at INTEGER NOT NULL
                )
                """
            )

            # Indexes for common queries
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS idx_category ON events(category)"
            )
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS idx_severity ON events(severity)"
            )
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS idx_region ON events(region)"
            )
            cursor.execute(
                "CREATE INDEX IF NOT EXISTS idx_timestamp ON events(timestamp)"
            )

            self.conn.commit()

            # Seed with historical events if empty
            cursor.execute("SELECT COUNT(*) FROM events")
            if cursor.fetchone()[0] == 0:
                self._seed_database()
        except sqlite3.OperationalError as e:
            logger.error(f"Database initialization failed: {e}")
            # Switch to in-memory if file-based fails
            self.conn = sqlite3.connect(":memory:")
            self.conn.row_factory = sqlite3.Row
            cursor = self.conn.cursor()

            # Recreate tables in memory
            cursor.execute(
                """
                CREATE TABLE IF NOT EXISTS events (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    description TEXT NOT NULL,
                    category TEXT NOT NULL,
                    severity TEXT NOT NULL,
                    region TEXT NOT NULL,
                    timestamp INTEGER NOT NULL,
                    source_urls TEXT,
                    actors TEXT,
                    keywords TEXT,
                    created_at INTEGER NOT NULL
                )
                """
            )
            self.conn.commit()
            self._seed_database()

    def _seed_database(self) -> None:
        """Load historical events from seed_data."""
        logger.info("Seeding database with historical events")
        seed_events = get_seed_events()
        for event in seed_events:
            self.store_event(event)

    def store_event(self, event: StoredEvent) -> None:
        """
        Store an event in the database.

        Args:
            event: StoredEvent to store
        """
        cursor = self.conn.cursor()

        try:
            timestamp_int = int(event.timestamp.timestamp())

            cursor.execute(
                """
                INSERT OR REPLACE INTO events
                (id, title, description, category, severity, region, timestamp, source_urls, actors, keywords, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    event.id,
                    event.title,
                    event.description,
                    event.category.value,
                    event.severity.value,
                    event.region,
                    timestamp_int,
                    json.dumps(event.source_urls),
                    json.dumps(event.actors),
                    json.dumps(event.keywords),
                    int(datetime.utcnow().timestamp()),
                ),
            )

            self.conn.commit()
        except sqlite3.Error as e:
            logger.error(f"Error storing event {event.id}: {e}")
            self.conn.rollback()

    def search_events(self, query: str, limit: int = 20) -> list[StoredEvent]:
        """
        Search events by text.

        Args:
            query: Search query
            limit: Maximum results to return

        Returns:
            List of matching StoredEvents
        """
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                SELECT * FROM events
                WHERE title LIKE ? OR description LIKE ? OR keywords LIKE ?
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (f"%{query}%", f"%{query}%", f"%{query}%", limit),
            )

            return [self._row_to_event(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            logger.error(f"Error searching events: {e}")
            return []

    def search_by_category(self, category: EventCategory, limit: int = 20) -> list[StoredEvent]:
        """Search events by category."""
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                SELECT * FROM events
                WHERE category = ?
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (category.value, limit),
            )

            return [self._row_to_event(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            logger.error(f"Error searching by category: {e}")
            return []

    def search_by_region(self, region: str, limit: int = 20) -> list[StoredEvent]:
        """Search events by region."""
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                SELECT * FROM events
                WHERE region LIKE ?
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (f"%{region}%", limit),
            )

            return [self._row_to_event(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            logger.error(f"Error searching by region: {e}")
            return []

    def get_all_events(self, limit: int = 100) -> list[StoredEvent]:
        """Get all events, ordered by timestamp descending."""
        cursor = self.conn.cursor()

        try:
            cursor.execute(
                """
                SELECT * FROM events
                ORDER BY timestamp DESC
                LIMIT ?
                """,
                (limit,),
            )

            return [self._row_to_event(row) for row in cursor.fetchall()]
        except sqlite3.Error as e:
            logger.error(f"Error retrieving all events: {e}")
            return []

    def get_event_by_id(self, event_id: str) -> Optional[StoredEvent]:
        """Retrieve a specific event by ID."""
        cursor = self.conn.cursor()

        try:
            cursor.execute("SELECT * FROM events WHERE id = ?", (event_id,))
            row = cursor.fetchone()
            return self._row_to_event(row) if row else None
        except sqlite3.Error as e:
            logger.error(f"Error retrieving event {event_id}: {e}")
            return None

    def _row_to_event(self, row: sqlite3.Row) -> StoredEvent:
        """Convert database row to StoredEvent."""
        return StoredEvent(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            category=EventCategory[row["category"]],
            severity=SeverityLevel[row["severity"]],
            region=row["region"],
            timestamp=datetime.fromtimestamp(row["timestamp"]),
            source_urls=json.loads(row["source_urls"] or "[]"),
            actors=json.loads(row["actors"] or "[]"),
            keywords=json.loads(row["keywords"] or "[]"),
        )

    def close(self) -> None:
        """Close database connection."""
        if self.conn:
            self.conn.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
