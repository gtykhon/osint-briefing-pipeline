"""Tests for event classification."""

import pytest

from models import EventCategory, SeverityLevel
from tagger import EventTagger


class TestEventTagger:
    """Test event classification."""

    def setup_method(self):
        """Initialize tagger for each test."""
        self.tagger = EventTagger(use_llm=False)

    def test_military_classification(self):
        """Test military event classification."""
        text = "Russian military exercise near Ukraine border with 50000 troops deployed"
        classification = self.tagger.classify_event(text)

        assert classification.category == EventCategory.MILITARY
        assert classification.confidence > 0.5

    def test_diplomatic_classification(self):
        """Test diplomatic event classification."""
        text = "US ambassador condemns actions, calls for emergency UN summit"
        classification = self.tagger.classify_event(text)

        assert classification.category == EventCategory.DIPLOMATIC
        assert classification.confidence > 0.3

    def test_economic_classification(self):
        """Test economic event classification."""
        text = "New trade sanctions imposed, tariffs increased on electronics and steel"
        classification = self.tagger.classify_event(text)

        assert classification.category == EventCategory.ECONOMIC
        assert classification.confidence > 0.5

    def test_humanitarian_classification(self):
        """Test humanitarian event classification."""
        text = "Refugee camps overwhelmed, 100000 civilians displaced from conflict zone"
        classification = self.tagger.classify_event(text)

        assert classification.category == EventCategory.HUMANITARIAN
        assert classification.confidence > 0.5

    def test_cyber_classification(self):
        """Test cyber event classification."""
        text = "Cyberattack on government infrastructure, power grid disrupted"
        classification = self.tagger.classify_event(text)

        assert classification.category == EventCategory.CYBER
        assert classification.confidence > 0.5

    def test_critical_severity(self):
        """Test critical severity detection."""
        text = "Critical military escalation: full-scale invasion with casualties reported"
        classification = self.tagger.classify_event(text)

        assert classification.severity == SeverityLevel.CRITICAL

    def test_elevated_severity(self):
        """Test elevated severity detection."""
        text = "Unusual military activity detected near border, heightened alert status"
        classification = self.tagger.classify_event(text)

        assert classification.severity in [
            SeverityLevel.ELEVATED,
            SeverityLevel.HIGH,
        ]

    def test_keywords_extraction(self):
        """Test keyword extraction."""
        text = "Military deployment with airstrikes and casualties in conflict zone"
        classification = self.tagger.classify_event(text)

        assert len(classification.keywords) > 0
        assert any(
            "military" in kw.lower() for kw in classification.keywords
        )

    def test_with_title(self):
        """Test classification with title."""
        title = "Russian Military Invasion"
        text = "Details of the military operation"
        classification = self.tagger.classify_event(text, title=title)

        assert classification.category == EventCategory.MILITARY
        assert classification.confidence > 0.5
