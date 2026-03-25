"""Collect articles from configurable RSS feeds."""

import logging
from typing import Optional

import feedparser

from ingestion.feed_config import DEFAULT_FEEDS
from ingestion.normalizer import ArticleNormalizer
from models import Article

logger = logging.getLogger(__name__)


class RSSCollector:
    """Fetch and normalize articles from RSS feeds."""

    def __init__(self, feeds: Optional[list[dict]] = None, timeout: int = 10):
        """
        Initialize collector.

        Args:
            feeds: List of feed dicts with 'name' and 'url' keys. Defaults to DEFAULT_FEEDS.
            timeout: Request timeout in seconds.
        """
        self.feeds = feeds or DEFAULT_FEEDS
        self.timeout = timeout
        self.normalizer = ArticleNormalizer()

    def collect_all(self) -> list[Article]:
        """
        Fetch and normalize articles from all configured feeds.

        Returns:
            List of normalized Article objects
        """
        articles = []

        for feed_config in self.feeds:
            feed_articles = self.collect_feed(
                feed_config["url"],
                feed_config["name"],
            )
            articles.extend(feed_articles)

        return articles

    def collect_feed(self, feed_url: str, source_name: str, limit: int = 20) -> list[Article]:
        """
        Fetch and normalize articles from a single RSS feed.

        Args:
            feed_url: URL to RSS feed
            source_name: Human-readable source name
            limit: Maximum articles to fetch per feed

        Returns:
            List of normalized Articles
        """
        articles = []

        try:
            logger.info(f"Fetching {source_name} from {feed_url}")
            feed = feedparser.parse(feed_url, agent="OSINT-Briefing-Pipeline/1.0")

            if feed.status != 200:
                logger.warning(f"Feed {source_name} returned status {feed.status}")
                return articles

            if not feed.entries:
                logger.warning(f"No entries in feed {source_name}")
                return articles

            for entry in feed.entries[:limit]:
                article = self.normalizer.normalize_feed_entry(entry, source_name)
                if article:
                    articles.append(article)

        except Exception as e:
            logger.error(f"Error collecting from {source_name}: {e}")

        return articles
