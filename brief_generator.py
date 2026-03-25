"""Generate structured geopolitical assessments."""

import logging
import os
from datetime import datetime
from typing import Optional

from matcher import HistoricalMatcher
from models import BriefSection, HistoricalPrecedent, StoredEvent, StructuredBrief

logger = logging.getLogger(__name__)


class BriefGenerator:
    """Synthesize structured briefs from events and historical context."""

    def __init__(self, use_llm: bool = False):
        """
        Initialize generator.

        Args:
            use_llm: If True, use Claude for narrative synthesis (requires ANTHROPIC_API_KEY).
        """
        self.use_llm = use_llm and bool(os.getenv("ANTHROPIC_API_KEY"))
        self.anthropic_client = None

        if self.use_llm:
            try:
                from anthropic import Anthropic
                self.anthropic_client = Anthropic()
            except ImportError:
                logger.warning("anthropic package not installed; using template-based briefing")
                self.use_llm = False

    def generate_brief(
        self,
        event: StoredEvent,
        precedents: list[HistoricalPrecedent],
    ) -> StructuredBrief:
        """
        Generate structured geopolitical assessment.

        Args:
            event: Current event to brief on
            precedents: Historical precedents for context

        Returns:
            StructuredBrief with all assessment sections
        """
        sections = []

        # Executive Summary
        sections.append(
            BriefSection(
                title="Executive Summary",
                content=self._generate_executive_summary(event),
            )
        )

        # Timeline
        sections.append(
            BriefSection(
                title="Timeline",
                content=self._generate_timeline(event),
            )
        )

        # Key Actors & Incentives
        sections.append(
            BriefSection(
                title="Key Actors & Incentives",
                content=self._generate_actors_analysis(event),
            )
        )

        # Escalation Signals
        sections.append(
            BriefSection(
                title="Escalation Signals",
                content=self._generate_escalation_signals(event),
            )
        )

        # Historical Precedents
        sections.append(
            BriefSection(
                title="Historical Precedents",
                content=self._generate_precedents_section(precedents),
            )
        )

        # Implications
        sections.append(
            BriefSection(
                title="Implications",
                content=self._generate_implications(event, precedents),
            )
        )

        # Recommended Monitoring Points
        sections.append(
            BriefSection(
                title="Recommended Monitoring Points",
                content=self._generate_monitoring_points(event),
            )
        )

        return StructuredBrief(
            event_title=event.title,
            generated_at=datetime.utcnow(),
            sections=sections,
        )

    def _generate_executive_summary(self, event: StoredEvent) -> str:
        """Generate 2-3 sentence crisis statement."""
        summary = f"{event.title} reported in {event.region}. "
        summary += f"Classified as {event.category.value} incident at {event.severity.value} severity level. "

        if event.actors:
            summary += f"Key actors involved: {', '.join(event.actors[:3])}."

        return summary

    def _generate_timeline(self, event: StoredEvent) -> str:
        """Generate chronological timeline."""
        lines = [
            f"**{event.timestamp.strftime('%Y-%m-%d %H:%M UTC')}**: Initial event reported",
            f"- Title: {event.title}",
            f"- Region: {event.region}",
            f"- Severity: {event.severity.value}",
            f"- Category: {event.category.value}",
        ]

        if event.source_urls:
            lines.append(f"- Sources: {', '.join(event.source_urls[:2])}")

        return "\n".join(lines)

    def _generate_actors_analysis(self, event: StoredEvent) -> str:
        """Generate actor incentives and roles."""
        if not event.actors:
            return "No specific actors identified in available reporting."

        lines = []
        for actor in event.actors[:5]:
            lines.append(f"**{actor}**")
            lines.append(self._actor_incentive(actor, event))

        return "\n\n".join(lines)

    def _actor_incentive(self, actor: str, event: StoredEvent) -> str:
        """Generate plausible actor incentive based on context."""
        actor_lower = actor.lower()

        if event.category.value == "MILITARY":
            if "russia" in actor_lower or "china" in actor_lower:
                return "- Strategic positioning and regional influence assertion"
            elif "nato" in actor_lower or "usa" in actor_lower or "eu" in actor_lower:
                return "- Deterrence and alliance commitment demonstration"
            else:
                return "- Self-defense and territorial sovereignty protection"

        elif event.category.value == "DIPLOMATIC":
            return "- Negotiation positioning and political legitimacy"

        elif event.category.value == "ECONOMIC":
            return "- Resource control and economic leverage"

        elif event.category.value == "HUMANITARIAN":
            return "- Crisis response and civilian protection"

        elif event.category.value == "POLITICAL":
            return "- Power consolidation and political legitimacy"

        elif event.category.value == "CYBER":
            return "- Intelligence gathering and operational advantage"

        elif event.category.value == "ENVIRONMENTAL":
            return "- Resource management and disaster response"

        return "- Undefined strategic objective"

    def _generate_escalation_signals(self, event: StoredEvent) -> str:
        """Generate indicators of potential escalation."""
        signals = []

        if event.severity in ["CRITICAL", "HIGH"]:
            signals.append("- Event already at elevated severity; escalation trajectory likely")

        if event.category.value == "MILITARY":
            signals.append("- Military mobilization detected; kinetic escalation risk HIGH")
            signals.append("- Monitor for: further troop movements, weapons deployments, command changes")

        if event.category.value == "CYBER":
            signals.append("- Cyber incidents often precede kinetic operations")
            signals.append("- Monitor for: infrastructure alerts, communication disruption, secondary attacks")

        if event.actors and len(event.actors) > 2:
            signals.append("- Multiple actors involved; coalition formation or proxy conflicts possible")

        if "diplomatic" in event.description.lower():
            signals.append("- Diplomatic isolation indicates failed negotiation; escalation likely")

        if not signals:
            signals.append("- No immediate escalation indicators present in current reporting")
            signals.append("- Continue monitoring for: political statements, military movements, sanctions announcements")

        return "\n".join(signals)

    def _generate_precedents_section(self, precedents: list[HistoricalPrecedent]) -> str:
        """Generate historical precedents with relevance scores."""
        if not precedents:
            return "No historical precedents retrieved for pattern matching."

        lines = []
        for i, precedent in enumerate(precedents, 1):
            lines.append(f"**{i}. {precedent.title}** (Relevance: {precedent.relevance_score:.0%})")
            lines.append(f"Date: {precedent.date.strftime('%B %Y')}")
            lines.append(f"Region: {precedent.region}")
            lines.append(f"Category: {precedent.category.value}")
            lines.append(f"Outcome: {precedent.outcome}")

            if precedent.parallel_indicators:
                lines.append("Parallels:")
                for indicator in precedent.parallel_indicators:
                    lines.append(f"  - {indicator}")

            lines.append("")

        return "\n".join(lines)

    def _generate_implications(
        self,
        event: StoredEvent,
        precedents: list[HistoricalPrecedent],
    ) -> str:
        """Generate projected implications if trajectory continues."""
        lines = []

        # Regional implications
        lines.append(f"**Regional Implications ({event.region}):**")
        if event.severity.value == "CRITICAL":
            lines.append("- Risk of spillover to adjacent regions or allied territories")
        lines.append(f"- Potential {event.category.value.lower()} escalation in coming days/weeks")
        lines.append("")

        # International implications
        lines.append("**International Implications:**")
        lines.append("- Likely to trigger diplomatic statements from major powers")
        lines.append("- UN/regional organizations may convene emergency sessions")
        lines.append("- Sanctions or counter-sanctions possible if economic factors present")
        lines.append("")

        # Long-term outlook based on precedents
        if precedents:
            avg_severity = sum(p.relevance_score for p in precedents) / len(precedents)
            if avg_severity > 0.7:
                lines.append("**Long-term Outlook:**")
                lines.append("- Historical precedents suggest escalation to crisis management phase")
                lines.append("- 3-6 month window for diplomatic de-escalation before structural change")
        else:
            lines.append("**Uncertainty Assessment:**")
            lines.append("- Limited historical parallels; trajectory difficult to predict")

        return "\n".join(lines)

    def _generate_monitoring_points(self, event: StoredEvent) -> str:
        """Generate recommended intelligence collection points."""
        monitors = []

        monitors.append("**Media & Reporting:**")
        monitors.append("- Reuters, AP, BBC (primary newswire)")
        monitors.append("- Regional sources: local media in affected region")
        monitors.append("")

        monitors.append("**Official Sources:**")
        monitors.append("- Government statements from involved nations")
        monitors.append("- UN statements, UNSC activity if Security Council engaged")
        monitors.append("")

        monitors.append("**Specialized Sources:**")
        if event.category.value == "MILITARY":
            monitors.append("- Military blogs, conflict reporting networks (e.g., Conflict Observatory)")
            monitors.append("- Satellite imagery providers (Maxar, Planet Labs)")
            monitors.append("- Signals intelligence indicators: radio traffic, communications changes")

        elif event.category.value == "CYBER":
            monitors.append("- CISA alerts and incident reports")
            monitors.append("- Security research organizations (Mandiant, Recorded Future)")

        elif event.category.value == "ECONOMIC":
            monitors.append("- Central bank statements and market data")
            monitors.append("- Trade association reports")

        monitors.append("")
        monitors.append("**Update Frequency:**")
        monitors.append("- CRITICAL events: 4-hour check-ins")
        monitors.append("- HIGH severity: daily updates")
        monitors.append("- ELEVATED: every 2-3 days")

        return "\n".join(monitors)
