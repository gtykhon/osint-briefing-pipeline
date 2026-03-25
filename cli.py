"""Command-line interface for the OSINT briefing pipeline."""

import argparse
import logging
import sys
from datetime import datetime

from brief_generator import BriefGenerator
from database import EventDatabase
from ingestion.rss_collector import RSSCollector
from matcher import HistoricalMatcher
from models import StoredEvent
from tagger import EventTagger

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


def cmd_ingest(args) -> None:
    """Ingest articles from RSS feeds and store in database."""
    print("Starting RSS feed ingestion...")

    collector = RSSCollector()
    articles = collector.collect_all()

    print(f"Collected {len(articles)} articles from RSS feeds")

    if not articles:
        print("No articles collected. Check feed URLs and network connectivity.")
        return

    db = EventDatabase()
    tagger = EventTagger(use_llm=args.use_llm)

    for i, article in enumerate(articles, 1):
        # Classify event
        classification = tagger.classify_event(
            article.text,
            title=article.title,
        )

        # Create and store event
        event = StoredEvent(
            id=f"ingested_{i}_{int(datetime.utcnow().timestamp())}",
            title=article.title,
            description=article.text[:500],
            category=classification.category,
            severity=classification.severity,
            region=article.region or "Unknown",
            timestamp=article.published,
            source_urls=[article.url] if article.url else [],
            keywords=classification.keywords,
        )

        db.store_event(event)

        if i % 5 == 0:
            print(f"Processed {i}/{len(articles)} articles")

    print(f"Ingestion complete. {len(articles)} events stored in database.")
    db.close()


def cmd_classify(args) -> None:
    """Classify a breaking event."""
    text = args.text
    title = args.title or "Breaking Event"

    print(f"Classifying event: {title}")
    print(f"Text: {text[:100]}...")

    tagger = EventTagger(use_llm=args.use_llm)
    classification = tagger.classify_event(text, title=title)

    print(f"\nClassification Results:")
    print(f"  Category: {classification.category.value}")
    print(f"  Severity: {classification.severity.value}")
    print(f"  Confidence: {classification.confidence:.1%}")
    print(f"  Keywords: {', '.join(classification.keywords)}")
    print(f"  Reasoning: {classification.reasoning}")


def cmd_brief(args) -> None:
    """Generate a complete structured briefing."""
    text = args.text
    title = args.title or "Geopolitical Event"

    print(f"Generating briefing for: {title}")

    # Classify event
    tagger = EventTagger(use_llm=args.use_llm)
    classification = tagger.classify_event(text, title=title)

    # Create event object
    event = StoredEvent(
        id=f"brief_{int(datetime.utcnow().timestamp())}",
        title=title,
        description=text,
        category=classification.category,
        severity=classification.severity,
        region=args.region or "Unknown Region",
        timestamp=datetime.utcnow(),
        keywords=classification.keywords,
    )

    # Find precedents
    db = EventDatabase()
    matcher = HistoricalMatcher(db)
    precedents = matcher.find_precedents(event, top_k=3)

    print(f"Found {len(precedents)} historical precedents")

    # Generate brief
    generator = BriefGenerator(use_llm=args.use_llm)
    brief = generator.generate_brief(event, precedents)

    # Output
    markdown = brief.to_markdown()
    print("\n" + "=" * 80)
    print(markdown)
    print("=" * 80)

    # Save to file if requested
    if args.output:
        with open(args.output, "w") as f:
            f.write(markdown)
        print(f"\nBrief saved to {args.output}")

    db.close()


def cmd_search(args) -> None:
    """Search event database."""
    query = args.query

    print(f"Searching for: {query}")

    db = EventDatabase()
    results = db.search_events(query, limit=args.limit)

    if not results:
        print("No events found matching query.")
        db.close()
        return

    print(f"\nFound {len(results)} events:\n")

    for event in results:
        print(f"Title: {event.title}")
        print(f"  Date: {event.timestamp.strftime('%Y-%m-%d')}")
        print(f"  Region: {event.region}")
        print(f"  Category: {event.category.value}")
        print(f"  Severity: {event.severity.value}")
        print(f"  Description: {event.description[:100]}...")
        print()

    db.close()


def cmd_list_events(args) -> None:
    """List events in database."""
    db = EventDatabase()

    if args.category:
        from models import EventCategory
        events = db.search_by_category(EventCategory[args.category.upper()], limit=args.limit)
        print(f"Events in category {args.category}:")
    elif args.region:
        events = db.search_by_region(args.region, limit=args.limit)
        print(f"Events in region {args.region}:")
    else:
        events = db.get_all_events(limit=args.limit)
        print(f"Most recent {len(events)} events:")

    print()

    for event in events:
        print(f"[{event.severity.value}] {event.title}")
        print(f"  Region: {event.region} | Category: {event.category.value}")
        print(f"  Date: {event.timestamp.strftime('%Y-%m-%d')}")
        print()

    db.close()


def main() -> None:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="OSINT Briefing Pipeline - Automated geopolitical analysis",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py ingest
  python cli.py classify "Russian military mobilization near Ukraine border"
  python cli.py brief "Military buildup detected" --region "Eastern Europe"
  python cli.py search "Ukraine military"
  python cli.py list --category MILITARY --limit 10
        """,
    )

    parser.add_argument(
        "--use-llm",
        action="store_true",
        help="Use Claude API for enhanced classification (requires ANTHROPIC_API_KEY)",
    )

    subparsers = parser.add_subparsers(dest="command", help="Command to execute")

    # Ingest command
    subparsers.add_parser("ingest", help="Ingest articles from RSS feeds")

    # Classify command
    classify_parser = subparsers.add_parser("classify", help="Classify a breaking event")
    classify_parser.add_argument("text", help="Event text to classify")
    classify_parser.add_argument("--title", help="Event title (optional)")

    # Brief command
    brief_parser = subparsers.add_parser("brief", help="Generate structured briefing")
    brief_parser.add_argument("text", help="Event description")
    brief_parser.add_argument("--title", help="Event title (optional)")
    brief_parser.add_argument("--region", help="Event region (optional)")
    brief_parser.add_argument("--output", "-o", help="Output file path (optional)")

    # Search command
    search_parser = subparsers.add_parser("search", help="Search event database")
    search_parser.add_argument("query", help="Search query")
    search_parser.add_argument("--limit", type=int, default=20, help="Maximum results (default: 20)")

    # List command
    list_parser = subparsers.add_parser("list", help="List events in database")
    list_parser.add_argument("--category", help="Filter by category (MILITARY, DIPLOMATIC, etc.)")
    list_parser.add_argument("--region", help="Filter by region")
    list_parser.add_argument("--limit", type=int, default=20, help="Maximum results (default: 20)")

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        sys.exit(1)

    try:
        if args.command == "ingest":
            cmd_ingest(args)
        elif args.command == "classify":
            cmd_classify(args)
        elif args.command == "brief":
            cmd_brief(args)
        elif args.command == "search":
            cmd_search(args)
        elif args.command == "list":
            cmd_list_events(args)
    except KeyboardInterrupt:
        print("\nOperation cancelled.")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
