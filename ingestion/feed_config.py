"""Default RSS feed configuration for public sources."""

DEFAULT_FEEDS = [
    # News Agencies
    {"name": "Reuters World", "url": "https://www.reuters.com/world"},
    {"name": "AP World", "url": "https://apnews.com/hub/world-news"},
    {"name": "BBC World", "url": "http://feeds.bbc.co.uk/news/world/rss.xml"},
    {"name": "Al Jazeera English", "url": "http://www.aljazeera.com/xml/feeds/latest.xml"},

    # Regional Sources
    {"name": "TASS", "url": "https://tass.com/world"},
    {"name": "Xinhua", "url": "http://english.xinhuanet.com/"},
    {"name": "DW English", "url": "https://www.dw.com/en/top-stories/s-9097"},

    # Conflict/Crisis Focused
    {"name": "VOA News", "url": "https://www.voanews.com/"},
    {"name": "RFE/RL", "url": "https://www.rferl.org/"},

    # Specialized
    {"name": "UN News", "url": "https://news.un.org/"},
    {"name": "OCHA ReliefWeb", "url": "https://reliefweb.int/"},
]

# Region keywords for automatic classification
REGION_KEYWORDS = {
    "Eastern Europe": ["Ukraine", "Russia", "Belarus", "Poland", "Moldova", "Baltics"],
    "Middle East": ["Syria", "Iraq", "Iran", "Israel", "Yemen", "Saudi Arabia", "UAE", "Lebanon"],
    "South Asia": ["India", "Pakistan", "Afghanistan", "Nepal", "Bangladesh"],
    "East Asia": ["China", "Taiwan", "North Korea", "South Korea", "Japan"],
    "South China Sea": ["Vietnam", "Philippines", "Malaysia", "Singapore", "Brunei", "Spratly"],
    "Sub-Saharan Africa": ["Sudan", "South Sudan", "Ethiopia", "Somalia", "DRC", "Nigeria"],
    "Europe": ["France", "Germany", "UK", "Italy", "Spain", "EU"],
    "Americas": ["USA", "Canada", "Mexico", "Venezuela", "Brazil"],
}

# Event keywords for automatic category tagging
CATEGORY_KEYWORDS = {
    "MILITARY": [
        "military", "army", "navy", "air force", "troops", "soldiers", "deployment",
        "exercise", "drill", "mobilization", "armed forces", "battalion", "brigade",
        "tactical", "combat", "casualties", "killed", "wounded", "attack", "strike",
        "missile", "warhead", "ammunition", "weapons", "gun", "tank", "aircraft",
    ],
    "DIPLOMATIC": [
        "ambassador", "envoy", "summit", "meeting", "talks", "negotiation", "agreement",
        "treaty", "accord", "protocol", "statement", "condemn", "protest", "dialogue",
        "embassy", "foreign ministry", "diplomatic", "relations", "recogn", "sanction",
    ],
    "ECONOMIC": [
        "sanction", "tariff", "trade", "export", "import", "embargo", "financial",
        "economic", "commerce", "business", "investment", "currency", "bank", "market",
        "price", "oil", "gas", "commodity", "profit", "revenue", "payment",
    ],
    "HUMANITARIAN": [
        "humanitarian", "refugee", "displaced", "humanitarian aid", "food", "shelter",
        "medical", "clinic", "hospital", "injury", "injured", "casualty", "civilian",
        "relief", "evacuation", "camp", "crisis", "emergency",
    ],
    "POLITICAL": [
        "election", "vote", "parliament", "government", "president", "minister", "opposition",
        "party", "political", "protest", "riot", "demonstration", "coup", "resign",
        "leader", "leadership", "cabinet", "congress",
    ],
    "CYBER": [
        "cyber", "cyberattack", "hack", "hacking", "data breach", "malware", "ransomware",
        "infrastructure", "computer", "network", "system", "digital", "online", "internet",
    ],
    "ENVIRONMENTAL": [
        "climate", "weather", "natural disaster", "earthquake", "tsunami", "flood",
        "drought", "hurricane", "tornado", "wildfire", "forest fire", "volcano",
        "environmental", "pollution", "contamination", "water", "air", "emission",
    ],
}

# Severity keywords
CRITICAL_KEYWORDS = [
    "critical", "emergency", "immediate", "urgent", "imminent", "active crisis",
    "all-out", "full-scale", "escalated", "collapse", "catastrophic",
]

HIGH_KEYWORDS = [
    "significant", "major", "escalation", "deterioration", "alert", "heightened",
    "confirmed", "verified", "casualties", "injured", "multiple", "widespread",
]

ELEVATED_KEYWORDS = [
    "unusual", "abnormal", "heightened", "alert", "monitor", "watch", "concern",
    "possible", "potential", "likely", "risk",
]
