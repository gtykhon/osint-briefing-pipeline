"""Historical precedent retrieval using pattern matching."""

import logging
from typing import Optional

from database import EventDatabase
from models import EventCategory, HistoricalPrecedent, SeverityLevel, StoredEvent

logger = logging.getLogger(__name__)


class HistoricalMatcher:
    """Find similar historical events for pattern comparison."""

    def __init__(self, db: EventDatabase):
        """
        Initialize matcher.

        Args:
            db: EventDatabase instance
        """
        self.db = db

    def find_precedents(
        self,
        event: StoredEvent,
        top_k: int = 3,
    ) -> list[HistoricalPrecedent]:
        """
        Find similar historical events.

        Args:
            event: Current event to match
            top_k: Number of precedents to return

        Returns:
            List of HistoricalPrecedent objects with relevance scores
        """
        all_events = self.db.get_all_events(limit=200)

        # Filter out the event itself if it's in the database
        candidates = [e for e in all_events if e.id != event.id]

        # Score each candidate
        scored = []
        for candidate in candidates:
            score = self._compute_similarity(event, candidate)
            if score > 0:
                precedent = self._event_to_precedent(candidate, score, event)
                scored.append(precedent)

        # Sort by relevance and return top K
        scored.sort(key=lambda x: x.relevance_score, reverse=True)
        return scored[:top_k]

    def _compute_similarity(self, event: StoredEvent, candidate: StoredEvent) -> float:
        """
        Compute similarity score between events.

        Scoring dimensions:
        - Region match (0.3 weight)
        - Category match (0.3 weight)
        - Actor overlap (0.2 weight)
        - Severity similarity (0.1 weight)
        - Keyword overlap (0.1 weight)

        Returns:
            Score from 0.0 to 1.0
        """
        score = 0.0

        # Region matching
        region_score = self._region_similarity(event.region, candidate.region)
        score += region_score * 0.3

        # Category matching
        if event.category == candidate.category:
            score += 1.0 * 0.3
        elif self._related_categories(event.category, candidate.category):
            score += 0.5 * 0.3

        # Actor overlap
        actor_score = self._actor_overlap(event.actors, candidate.actors)
        score += actor_score * 0.2

        # Severity similarity
        severity_score = self._severity_similarity(event.severity, candidate.severity)
        score += severity_score * 0.1

        # Keyword overlap
        keyword_score = self._keyword_overlap(event.keywords, candidate.keywords)
        score += keyword_score * 0.1

        return min(1.0, score)

    def _region_similarity(self, region1: str, region2: str) -> float:
        """Compute region similarity (exact/adjacent regions score higher)."""
        if region1.lower() == region2.lower():
            return 1.0

        # Define regional clusters
        clusters = {
            "eastern_europe": {"Eastern Europe", "Caucasus", "Balkans"},
            "middle_east": {"Middle East", "North Africa", "Arabian Peninsula"},
            "east_asia": {"East Asia", "South China Sea", "Pacific"},
            "south_asia": {"South Asia", "Indian Ocean"},
            "europe": {"Europe", "Western Europe", "Central Europe"},
            "africa": {"Sub-Saharan Africa", "North Africa"},
            "americas": {"Americas", "Central America", "South America"},
        }

        for cluster_regions in clusters.values():
            r1_normalized = region1.lower()
            r2_normalized = region2.lower()

            r1_in = any(r in r1_normalized for r in cluster_regions)
            r2_in = any(r in r2_normalized for r in cluster_regions)

            if r1_in and r2_in:
                return 0.6  # Adjacent regions

        return 0.0

    def _related_categories(self, cat1: EventCategory, cat2: EventCategory) -> bool:
        """Check if categories are related."""
        related = {
            EventCategory.MILITARY: {EventCategory.DIPLOMATIC, EventCategory.CYBER},
            EventCategory.DIPLOMATIC: {EventCategory.MILITARY, EventCategory.ECONOMIC},
            EventCategory.ECONOMIC: {EventCategory.DIPLOMATIC, EventCategory.POLITICAL},
            EventCategory.HUMANITARIAN: {EventCategory.MILITARY, EventCategory.ENVIRONMENTAL},
            EventCategory.POLITICAL: {EventCategory.ECONOMIC, EventCategory.DIPLOMATIC},
            EventCategory.CYBER: {EventCategory.MILITARY},
            EventCategory.ENVIRONMENTAL: {EventCategory.HUMANITARIAN},
        }

        return cat2 in related.get(cat1, set())

    def _actor_overlap(self, actors1: list[str], actors2: list[str]) -> float:
        """Compute overlap between actor lists."""
        if not actors1 or not actors2:
            return 0.0

        set1 = {a.lower() for a in actors1}
        set2 = {a.lower() for a in actors2}

        intersection = set1 & set2
        union = set1 | set2

        if not union:
            return 0.0

        return len(intersection) / len(union)

    def _severity_similarity(self, sev1: SeverityLevel, sev2: SeverityLevel) -> float:
        """Compute severity similarity."""
        if sev1 == sev2:
            return 1.0

        severity_order = [
            SeverityLevel.ROUTINE,
            SeverityLevel.ELEVATED,
            SeverityLevel.HIGH,
            SeverityLevel.CRITICAL,
        ]

        idx1 = severity_order.index(sev1)
        idx2 = severity_order.index(sev2)

        distance = abs(idx1 - idx2)
        return 1.0 - (distance / 3.0)

    def _keyword_overlap(self, keywords1: list[str], keywords2: list[str]) -> float:
        """Compute keyword overlap."""
        if not keywords1 or not keywords2:
            return 0.0

        set1 = {k.lower() for k in keywords1}
        set2 = {k.lower() for k in keywords2}

        intersection = set1 & set2
        union = set1 | set2

        if not union:
            return 0.0

        return len(intersection) / len(union)

    def _event_to_precedent(
        self,
        event: StoredEvent,
        relevance_score: float,
        current_event: StoredEvent,
    ) -> HistoricalPrecedent:
        """Convert StoredEvent to HistoricalPrecedent with parallel analysis."""
        parallels = self._identify_parallels(current_event, event)

        return HistoricalPrecedent(
            id=event.id,
            title=event.title,
            description=event.description,
            date=event.timestamp,
            region=event.region,
            category=event.category,
            outcome="Escalated to direct military conflict" if event.severity == SeverityLevel.CRITICAL else "Contained through diplomatic engagement",
            relevance_score=relevance_score,
            parallel_indicators=parallels,
        )

    def _identify_parallels(self, current: StoredEvent, historical: StoredEvent) -> list[str]:
        """Identify specific parallel indicators between events."""
        parallels = []

        # Shared category
        if current.category == historical.category:
            parallels.append(f"Similar event type: {current.category.value}")

        # Regional overlap
        if current.region.lower() in historical.region.lower() or historical.region.lower() in current.region.lower():
            parallels.append(f"Same region involved: {historical.region}")

        # Shared actors
        shared_actors = set(a.lower() for a in current.actors) & set(
            a.lower() for a in historical.actors
        )
        if shared_actors:
            parallels.append(f"Same actors involved: {', '.join(shared_actors)}")

        # Escalation pattern
        if current.severity == SeverityLevel.CRITICAL and historical.severity == SeverityLevel.CRITICAL:
            parallels.append("Both reached critical escalation level")

        # Shared keywords
        shared_kw = set(k.lower() for k in current.keywords) & set(
            k.lower() for k in historical.keywords
        )
        if shared_kw:
            parallels.append(f"Shared indicators: {', '.join(list(shared_kw)[:3])}")

        return parallels[:3]  # Return top 3 parallels
