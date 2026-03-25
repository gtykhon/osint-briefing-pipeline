"""Normalize articles from various sources to common schema."""

from datetime import datetime
from typing import Optional

from models import Article


class ArticleNormalizer:
    """Convert feed entries to standardized Article objects."""

    @staticmethod
    def normalize_feed_entry(entry: dict, source_name: str) -> Optional[Article]:
        """
        Normalize a feedparser entry to Article.

        Args:
            entry: feedparser entry dict
            source_name: name of the news source

        Returns:
            Normalized Article or None if required fields missing
        """
        try:
            title = entry.get("title", "").strip()
            if not title:
                return None

            # Extract URL
            url = entry.get("link", "")
            if not url and "id" in entry:
                url = entry["id"]

            # Parse publication date
            published = ArticleNormalizer._parse_date(entry)

            # Extract text (prefer summary over content)
            text = ""
            if "summary" in entry:
                text = entry["summary"].strip()
            elif "description" in entry:
                text = entry["description"].strip()
            elif "content" in entry:
                if isinstance(entry["content"], list) and entry["content"]:
                    text = entry["content"][0].get("value", "").strip()

            if not text:
                text = title

            return Article(
                title=title,
                source=source_name,
                url=url,
                published=published,
                text=text,
            )
        except Exception as e:
            print(f"Error normalizing entry from {source_name}: {e}")
            return None

    @staticmethod
    def _parse_date(entry: dict) -> datetime:
        """Extract and parse publication date from entry."""
        import time

        # Try different date fields
        for field in ["published", "updated", "date"]:
            if field in entry and entry[field]:
                try:
                    # feedparser returns struct_time for most entries
                    if hasattr(entry[field], "tm_year"):
                        return datetime(*entry[field][:6])
                    # Fallback: try parsing as string
                    elif isinstance(entry[field], str):
                        return datetime.fromisoformat(entry[field])
                except (ValueError, TypeError, AttributeError):
                    continue

        # Fallback to current time if no date found
        return datetime.utcnow()

    @staticmethod
    def extract_text_preview(text: str, length: int = 500) -> str:
        """Extract clean text preview, removing HTML/XML if present."""
        import re

        # Remove HTML tags
        text = re.sub(r"<[^>]+>", "", text)
        # Remove multiple spaces
        text = re.sub(r"\s+", " ", text)
        # Truncate
        if len(text) > length:
            text = text[:length].rsplit(" ", 1)[0] + "..."

        return text.strip()
