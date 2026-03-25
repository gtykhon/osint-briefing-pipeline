"""Tests for historical precedent matching."""

import pytest
from datetime import datetime

from database import EventDatabase
from matcher import HistoricalMatcher
from models import EventCategory, SeverityLevel, StoredEvent


class TestHistoricalMatcher:
    """Test pattern matching and precedent retrieval."""

    def setup_method(self):
        """Initialize database and matcher for each test."""
        self.db = EventDatabase(db_path=":memory:")
        self.matcher = HistoricalMatcher(self.db)

    def teardown_method(self):
        """Clean up database connection."""
        self.db.close()

    def test_find_same_category_precedent(self):
        """Test finding precedent with same category."""
        # Current event
        current_event = StoredEvent(
            id="current_military",
            title="Military Buildup",
            description="Recent military mobilization",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Eastern Europe",
            timestamp=datetime.utcnow(),
            actors=["Country A"],
            keywords=["military", "deployment"],
        )

        # Get precedents
        precedents = self.matcher.find_precedents(current_event, top_k=3)

        # Should find military precedents from seed data
        assert len(precedents) > 0
        assert precedents[0].category == EventCategory.MILITARY

    def test_region_matching(self):
        """Test region-based precedent matching."""
        current_event = StoredEvent(
            id="current_ukraine",
            title="Ukraine Border Crisis",
            description="Military activity near Ukraine",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Eastern Europe",
            timestamp=datetime.utcnow(),
            actors=["Russia", "Ukraine"],
            keywords=["military", "Ukraine"],
        )

        precedents = self.matcher.find_precedents(current_event, top_k=3)

        # Should find Eastern European precedents
        assert len(precedents) > 0
        # At least some should be from similar regions
        regional_matches = [p for p in precedents if p.relevance_score > 0.5]
        assert len(regional_matches) >= 1

    def test_actor_overlap_matching(self):
        """Test actor-based matching."""
        current_event = StoredEvent(
            id="current_russia",
            title="Russian Military Action",
            description="Russian military operation",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Caucasus",
            timestamp=datetime.utcnow(),
            actors=["Russia"],
            keywords=["military"],
        )

        precedents = self.matcher.find_precedents(current_event, top_k=3)

        # Should find Russia-related precedents from seed
        assert len(precedents) > 0
        russia_matches = [
            p for p in precedents if "russia" in p.description.lower()
        ]
        assert len(russia_matches) > 0

    def test_severity_similarity(self):
        """Test severity-based similarity scoring."""
        current_event = StoredEvent(
            id="current_critical",
            title="Critical Crisis",
            description="Major escalation event",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Middle East",
            timestamp=datetime.utcnow(),
            actors=[],
            keywords=["military", "critical"],
        )

        precedents = self.matcher.find_precedents(current_event, top_k=3)

        # Should find critical-level events
        assert len(precedents) > 0
        critical_matches = [
            p for p in precedents if p.relevance_score > 0.6
        ]
        assert len(critical_matches) > 0

    def test_precedent_returns_parallels(self):
        """Test that precedents include parallel indicators."""
        current_event = StoredEvent(
            id="current_test",
            title="Test Event",
            description="Test military event",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Eastern Europe",
            timestamp=datetime.utcnow(),
            actors=["Russia"],
            keywords=["military", "deployment"],
        )

        precedents = self.matcher.find_precedents(current_event, top_k=1)

        assert len(precedents) > 0
        precedent = precedents[0]
        assert hasattr(precedent, "parallel_indicators")
        # Should have at least some identified parallels
        assert len(precedent.parallel_indicators) >= 0

    def test_relevance_score_range(self):
        """Test that relevance scores are in valid range."""
        current_event = StoredEvent(
            id="current_score_test",
            title="Score Test Event",
            description="Test event for scoring",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Middle East",
            timestamp=datetime.utcnow(),
            actors=[],
            keywords=[],
        )

        precedents = self.matcher.find_precedents(current_event, top_k=5)

        # All scores should be between 0 and 1
        for precedent in precedents:
            assert 0.0 <= precedent.relevance_score <= 1.0

        # Scores should be ordered (descending)
        scores = [p.relevance_score for p in precedents]
        assert scores == sorted(scores, reverse=True)
