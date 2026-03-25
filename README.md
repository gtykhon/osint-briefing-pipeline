# OSINT Briefing Pipeline

**Automated geopolitical situational assessments from public sources**

[Read the full engineering write-up on LinkedIn →](https://www.linkedin.com/in/grygorii-t/recent-activity/all/)

## The Problem

When major geopolitical events break, the synthesis bottleneck is severe: turning raw reporting into structured situational assessments takes 3-4 hours of manual analysis. Multiple sources must be cross-referenced, historical parallels identified, actor incentives decoded, and escalation signals extracted. In a fast-moving crisis, this speed-to-insight gap is costly.

## Architecture

The pipeline transforms breaking developments into structured briefs in ~5 minutes through five sequential components:

```
Public Sources (RSS Feeds)
         ↓
   [Ingestion] — Normalize articles to common schema
         ↓
   [Tagger] — Classify events by category and severity
         ↓
   [Database] — Store and index 100+ events
         ↓
   [Matcher] — Retrieve similar historical precedents
         ↓
[Brief Generator] — Synthesize structured assessment
         ↓
   Markdown Brief
```

### Component Responsibilities

1. **Ingestion** (`ingestion/`): Collect articles from 50+ public RSS feeds (Reuters, AP, BBC, Al Jazeera, etc.) and normalize to common schema.

2. **Tagger** (`tagger.py`): Classify each event by category (MILITARY, DIPLOMATIC, ECONOMIC, HUMANITARIAN, POLITICAL, CYBER, ENVIRONMENTAL) and severity (ROUTINE, ELEVATED, HIGH, CRITICAL) using keyword matching and optional LLM enhancement.

3. **Database** (`database.py`): SQLite-backed event store with full-text search, region/category indexing, and 20+ pre-loaded historical events (Georgia 2008, Crimea 2014, South China Sea incidents, etc.).

4. **Matcher** (`matcher.py`): Retrieve the 3 most similar historical precedents using weighted scoring across region, category, actor similarity, and escalation pattern.

5. **Brief Generator** (`brief_generator.py`): Synthesize structured assessment with executive summary, timeline, key actors & incentives, escalation signals, historical precedents, implications, and monitoring points.

## Event Classification

Events are classified along two dimensions:

**Categories:**
- MILITARY — military mobilization, deployments, exercises, armed incidents
- DIPLOMATIC — statements, agreements, treaties, summits
- ECONOMIC — sanctions, trade disputes, financial flows
- HUMANITARIAN — civilian casualties, refugee flows, aid operations
- POLITICAL — elections, leadership changes, internal instability
- CYBER — attacks, infrastructure disruption, data breaches
- ENVIRONMENTAL — natural disasters, climate impacts, resource scarcity

**Severity Levels:**
- ROUTINE — normal activity, low escalation risk
- ELEVATED — unusual activity, warrants monitoring
- HIGH — significant escalation risk, immediate attention
- CRITICAL — imminent conflict, active crisis

## Pattern Matching

Historical precedents are retrieved by computing similarity across:
- **Region match** (exact/adjacent regions score higher)
- **Category match** (same event class scores higher)
- **Actor similarity** (shared adversaries/allies increase score)
- **Escalation pattern** (similar crisis progressions are flagged)

Each match is weighted and ranked; the top 3 are returned with relevance scores and parallel narrative.

## Brief Structure

Generated briefs include:

- **Executive Summary** — 2-3 sentence crisis statement
- **Timeline** — chronological events from this briefing session
- **Key Actors & Incentives** — who is involved and what they want
- **Escalation Signals** — specific indicators of further deterioration
- **Historical Precedents** — 3 similar past events with parallels
- **Implications** — projected outcomes if trajectory continues
- **Recommended Monitoring Points** — specific data sources and signals to watch

Output is Markdown, ready for distribution or further analysis.

## Getting Started

### Installation

```bash
git clone <repo-url>
cd osint-briefing-pipeline
pip install -r requirements.txt
```

### Usage

**Ingest from RSS feeds:**
```bash
python cli.py ingest
```

**Classify a breaking event:**
```bash
python cli.py classify "Russian military exercise near Ukraine border"
```

**Generate a full briefing:**
```bash
python cli.py brief "Military buildup at Taiwan Strait"
```

**Search the event database:**
```bash
python cli.py search "Ukraine military"
```

### Environment Variables

Optional LLM-enhanced tagger/brief generator:
```bash
ANTHROPIC_API_KEY=sk-...  # Claude API key for enhanced analysis
```

Without the API key, the pipeline uses keyword-based classification and template-based brief generation.

## Project Context

Originally prototyped as a Claude Project for personal use in geopolitical analysis. This reference implementation demonstrates the architecture pattern with public-domain historical data, designed to be extensible for production use cases where reliability and auditability are paramount.

## Author

**Grygorii T.**
LinkedIn: [linkedin.com/in/grygorii-t](https://www.linkedin.com/in/grygorii-t)
GitHub: [github.com/gtykhon](https://github.com/gtykhon)
