"""Classify events by category and severity."""

import logging
import os
import re
from typing import Optional

from ingestion.feed_config import CATEGORY_KEYWORDS, CRITICAL_KEYWORDS, ELEVATED_KEYWORDS, HIGH_KEYWORDS
from models import EventCategory, EventClassification, SeverityLevel

logger = logging.getLogger(__name__)


class EventTagger:
    """Classify events using keyword matching and optional LLM enhancement."""

    def __init__(self, use_llm: bool = False):
        """
        Initialize tagger.

        Args:
            use_llm: If True, use Claude API for enhanced classification (requires ANTHROPIC_API_KEY).
        """
        self.use_llm = use_llm and bool(os.getenv("ANTHROPIC_API_KEY"))
        self.anthropic_client = None

        if self.use_llm:
            try:
                from anthropic import Anthropic
                self.anthropic_client = Anthropic()
            except ImportError:
                logger.warning("anthropic package not installed; using keyword-based tagging only")
                self.use_llm = False

    def classify_event(
        self,
        text: str,
        title: Optional[str] = None,
    ) -> EventClassification:
        """
        Classify an event by category and severity.

        Args:
            text: Event description
            title: Optional event title (used for LLM classification)

        Returns:
            EventClassification with category, severity, and confidence
        """
        combined_text = f"{title} {text}".lower() if title else text.lower()

        if self.use_llm:
            return self._classify_with_llm(title or text, text)

        return self._classify_with_keywords(combined_text)

    def _classify_with_keywords(self, text: str) -> EventClassification:
        """Classify using keyword matching."""
        text_lower = text.lower()

        # Determine category
        category_scores = {}
        matched_keywords = []

        for category, keywords in CATEGORY_KEYWORDS.items():
            matches = [kw for kw in keywords if kw in text_lower]
            if matches:
                category_scores[category] = len(matches)
                matched_keywords.extend(matches)

        if not category_scores:
            category = EventCategory.DIPLOMATIC
            confidence = 0.3
        else:
            # Pick category with most keyword matches
            category_name = max(category_scores, key=category_scores.get)
            category = EventCategory[category_name]
            confidence = min(0.95, 0.5 + (category_scores[category_name] * 0.1))

        # Determine severity
        severity = self._determine_severity(text_lower)

        unique_keywords = list(set(matched_keywords))
        reasoning = f"Matched {len(unique_keywords)} keywords: {', '.join(unique_keywords[:5])}"
        if len(unique_keywords) > 5:
            reasoning += f" (+{len(unique_keywords) - 5} more)"

        return EventClassification(
            category=category,
            severity=severity,
            confidence=confidence,
            keywords=list(set(matched_keywords))[:10],
            reasoning=reasoning,
        )

    def _classify_with_llm(self, title: str, description: str) -> EventClassification:
        """Classify using Claude API."""
        try:
            categories = ", ".join([c.value for c in EventCategory])
            severities = ", ".join([s.value for s in SeverityLevel])

            prompt = f"""Classify the following geopolitical event:

Title: {title}

Description: {description}

Classify as:
1. Category (one of: {categories})
2. Severity Level (one of: {severities})
3. Confidence (0.0-1.0)
4. Key keywords (comma-separated)

Respond in format:
CATEGORY: <category>
SEVERITY: <severity>
CONFIDENCE: <float>
KEYWORDS: <comma-separated keywords>
REASONING: <brief reasoning>"""

            message = self.anthropic_client.messages.create(
                model="claude-3-5-sonnet-20241022",
                max_tokens=200,
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
            )

            response_text = message.content[0].text

            # Parse response
            lines = response_text.strip().split("\n")
            result = {}
            for line in lines:
                if ":" in line:
                    key, value = line.split(":", 1)
                    result[key.strip()] = value.strip()

            category = EventCategory[result.get("CATEGORY", "DIPLOMATIC")]
            severity = SeverityLevel[result.get("SEVERITY", "ELEVATED")]
            confidence = float(result.get("CONFIDENCE", "0.7"))
            keywords = [k.strip() for k in result.get("KEYWORDS", "").split(",")]
            reasoning = result.get("REASONING", "LLM classification")

            return EventClassification(
                category=category,
                severity=severity,
                confidence=min(1.0, max(0.0, confidence)),
                keywords=[k for k in keywords if k][:10],
                reasoning=reasoning,
            )

        except Exception as e:
            logger.error(f"LLM classification failed: {e}; falling back to keywords")
            return self._classify_with_keywords(f"{title} {description}".lower())

    def _determine_severity(self, text: str) -> SeverityLevel:
        """Determine severity level based on keywords."""
        text_lower = text.lower()

        if any(kw in text_lower for kw in CRITICAL_KEYWORDS):
            return SeverityLevel.CRITICAL

        if any(kw in text_lower for kw in HIGH_KEYWORDS):
            return SeverityLevel.HIGH

        if any(kw in text_lower for kw in ELEVATED_KEYWORDS):
            return SeverityLevel.ELEVATED

        return SeverityLevel.ROUTINE
