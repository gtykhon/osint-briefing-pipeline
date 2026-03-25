"""Data classes for the OSINT briefing pipeline."""

from dataclasses import dataclass, field
from datetime import datetime
from enum import Enum
from typing import Optional


class EventCategory(str, Enum):
    """Classification categories for geopolitical events."""
    MILITARY = "MILITARY"
    DIPLOMATIC = "DIPLOMATIC"
    ECONOMIC = "ECONOMIC"
    HUMANITARIAN = "HUMANITARIAN"
    POLITICAL = "POLITICAL"
    CYBER = "CYBER"
    ENVIRONMENTAL = "ENVIRONMENTAL"


class SeverityLevel(str, Enum):
    """Severity levels for event escalation."""
    ROUTINE = "ROUTINE"
    ELEVATED = "ELEVATED"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


@dataclass
class Article:
    """Ingested article from RSS feed."""
    title: str
    source: str
    url: str
    published: datetime
    text: str
    region: Optional[str] = None
    tags: list[str] = field(default_factory=list)


@dataclass
class EventClassification:
    """Classification result for an event."""
    category: EventCategory
    severity: SeverityLevel
    confidence: float  # 0.0 to 1.0
    keywords: list[str] = field(default_factory=list)
    reasoning: str = ""


@dataclass
class StoredEvent:
    """Event stored in the database."""
    id: str
    title: str
    description: str
    category: EventCategory
    severity: SeverityLevel
    region: str
    timestamp: datetime
    source_urls: list[str] = field(default_factory=list)
    actors: list[str] = field(default_factory=list)
    keywords: list[str] = field(default_factory=list)


@dataclass
class HistoricalPrecedent:
    """Historical event used as comparison."""
    id: str
    title: str
    description: str
    date: datetime
    region: str
    category: EventCategory
    outcome: str
    relevance_score: float  # 0.0 to 1.0
    parallel_indicators: list[str] = field(default_factory=list)


@dataclass
class BriefSection:
    """A section of the generated brief."""
    title: str
    content: str


@dataclass
class StructuredBrief:
    """Complete structured geopolitical assessment."""
    event_title: str
    generated_at: datetime
    sections: list[BriefSection] = field(default_factory=list)

    def to_markdown(self) -> str:
        """Export brief as Markdown."""
        lines = [
            f"# {self.event_title}",
            f"*Generated: {self.generated_at.strftime('%Y-%m-%d %H:%M:%S UTC')}*",
            "",
        ]
        for section in self.sections:
            lines.append(f"## {section.title}")
            lines.append("")
            lines.append(section.content)
            lines.append("")
        return "\n".join(lines)
