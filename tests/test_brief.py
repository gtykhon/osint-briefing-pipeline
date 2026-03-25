"""Tests for brief generation."""

import pytest
from datetime import datetime

from brief_generator import BriefGenerator
from database import EventDatabase
from matcher import HistoricalMatcher
from models import EventCategory, SeverityLevel, StoredEvent, StructuredBrief


class TestBriefGenerator:
    """Test structured briefing generation."""

    def setup_method(self):
        """Initialize generator and database for each test."""
        self.generator = BriefGenerator(use_llm=False)
        self.db = EventDatabase(db_path=":memory:")
        self.matcher = HistoricalMatcher(self.db)

    def teardown_method(self):
        """Clean up."""
        self.db.close()

    def test_generate_brief_returns_structured_brief(self):
        """Test that generate_brief returns StructuredBrief."""
        event = StoredEvent(
            id="test_event",
            title="Test Military Event",
            description="A test military escalation event",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Eastern Europe",
            timestamp=datetime.utcnow(),
            actors=["Country A", "Country B"],
            keywords=["military", "escalation"],
        )

        precedents = self.matcher.find_precedents(event, top_k=3)
        brief = self.generator.generate_brief(event, precedents)

        assert isinstance(brief, StructuredBrief)
        assert brief.event_title == event.title
        assert len(brief.sections) > 0

    def test_brief_contains_all_sections(self):
        """Test that brief contains all required sections."""
        event = StoredEvent(
            id="test_event_2",
            title="Test Event",
            description="Test description",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Middle East",
            timestamp=datetime.utcnow(),
            actors=["Actor1"],
            keywords=[],
        )

        precedents = self.matcher.find_precedents(event, top_k=3)
        brief = self.generator.generate_brief(event, precedents)

        section_titles = [s.title for s in brief.sections]

        assert "Executive Summary" in section_titles
        assert "Timeline" in section_titles
        assert "Key Actors & Incentives" in section_titles
        assert "Escalation Signals" in section_titles
        assert "Historical Precedents" in section_titles
        assert "Implications" in section_titles
        assert "Recommended Monitoring Points" in section_titles

    def test_brief_to_markdown(self):
        """Test markdown export."""
        event = StoredEvent(
            id="test_event_3",
            title="Markdown Test Event",
            description="Test markdown export",
            category=EventCategory.DIPLOMATIC,
            severity=SeverityLevel.HIGH,
            region="Europe",
            timestamp=datetime.utcnow(),
            actors=["Nation1", "Nation2"],
            keywords=["diplomatic"],
        )

        precedents = self.matcher.find_precedents(event, top_k=2)
        brief = self.generator.generate_brief(event, precedents)
        markdown = brief.to_markdown()

        # Should contain event title as H1
        assert f"# {event.title}" in markdown

        # Should contain section titles as H2
        assert "## Executive Summary" in markdown
        assert "## Timeline" in markdown

        # Should contain timestamp
        assert "Generated:" in markdown

    def test_executive_summary_not_empty(self):
        """Test that executive summary is generated."""
        event = StoredEvent(
            id="test_summary",
            title="Summary Test",
            description="Test event for summary",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Asia",
            timestamp=datetime.utcnow(),
            actors=["Country A"],
            keywords=["military"],
        )

        precedents = []
        brief = self.generator.generate_brief(event, precedents)

        summary_section = next(
            (s for s in brief.sections if s.title == "Executive Summary"),
            None,
        )
        assert summary_section is not None
        assert len(summary_section.content) > 0
        assert event.title in summary_section.content

    def test_escalation_signals_critical_event(self):
        """Test that critical events generate escalation signals."""
        event = StoredEvent(
            id="test_escalation",
            title="Critical Escalation Event",
            description="Critical military event",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Conflict Zone",
            timestamp=datetime.utcnow(),
            actors=["Aggressor", "Defender"],
            keywords=["military", "critical"],
        )

        precedents = []
        brief = self.generator.generate_brief(event, precedents)

        escalation_section = next(
            (s for s in brief.sections if s.title == "Escalation Signals"),
            None,
        )
        assert escalation_section is not None
        assert len(escalation_section.content) > 0
        # Critical events should mention escalation
        assert "escalat" in escalation_section.content.lower()

    def test_monitoring_points_generated(self):
        """Test that monitoring points are included."""
        event = StoredEvent(
            id="test_monitoring",
            title="Monitoring Test",
            description="Test event",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Test Region",
            timestamp=datetime.utcnow(),
            actors=[],
            keywords=[],
        )

        precedents = []
        brief = self.generator.generate_brief(event, precedents)

        monitoring_section = next(
            (s for s in brief.sections if s.title == "Recommended Monitoring Points"),
            None,
        )
        assert monitoring_section is not None
        assert len(monitoring_section.content) > 0
        # Should mention news sources
        assert any(
            source in monitoring_section.content
            for source in ["Reuters", "AP", "BBC"]
        )
