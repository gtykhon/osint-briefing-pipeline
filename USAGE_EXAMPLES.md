# OSINT Briefing Pipeline — Usage Examples

## Example 1: Classify a Military Event

```bash
$ python cli.py classify "Russian military exercise near Ukraine border with 50000 troops"
```

**Output:**
```
Classifying event: Russian military exercise near Ukraine border with 50000 troops
Text: Russian military exercise near Ukraine border with 50000 troops...

Classification Results:
  Category: MILITARY
  Severity: ROUTINE
  Confidence: 80.0%
  Keywords: military, exercise, troops
  Reasoning: Matched 3 keywords: military, exercise, troops
```

---

## Example 2: Classify an Environmental Event

```bash
$ python cli.py classify "7.8 magnitude earthquake causes tsunami and natural disaster in Turkey and Syria"
```

**Output:**
```
Classifying event: 7.8 magnitude earthquake causes tsunami and natural disaster in Turkey and Syria
Text: 7.8 magnitude earthquake causes tsunami and natural disaster in Turkey and Syria...

Classification Results:
  Category: ENVIRONMENTAL
  Severity: ROUTINE
  Confidence: 80.0%
  Keywords: natural disaster, earthquake, tsunami
  Reasoning: Matched 3 keywords: natural disaster, earthquake, tsunami
```

---

## Example 3: Generate Full Briefing

```bash
$ python cli.py brief \
  "Military buildup detected with 150000 troops and heavy weapons mobilization for major military exercise" \
  --title "Large-Scale Military Mobilization" \
  --region "Eastern Europe" \
  --output "briefing_2026_03_25.md"
```

**Output Preview:**
```
# Large-Scale Military Mobilization
*Generated: 2026-03-25 20:32:33 UTC*

## Executive Summary

Large-Scale Military Mobilization reported in Eastern Europe. Classified as MILITARY 
incident at HIGH severity level.

## Timeline

**2026-03-25 20:32 UTC**: Initial event reported
- Title: Large-Scale Military Mobilization
- Region: Eastern Europe
- Severity: HIGH
- Category: MILITARY

## Key Actors & Incentives

No specific actors identified in available reporting.

## Escalation Signals

- Event already at elevated severity; escalation trajectory likely
- Military mobilization detected; kinetic escalation risk HIGH
- Monitor for: further troop movements, weapons deployments, command changes

## Historical Precedents

**1. Russian Annexation of Crimea** (Relevance: 68%)
Date: March 2014
Region: Eastern Europe
Category: MILITARY
Outcome: Escalated to direct military conflict
Parallels:
  - Similar event type: MILITARY
  - Same region involved: Eastern Europe
  - Shared indicators: military

**2. Ukraine Civil Unrest and Russian Intervention** (Relevance: 68%)
Date: February 2014
...
```

Brief saved to `briefing_2026_03_25.md`

---

## Example 4: Search Events

```bash
$ python cli.py search "Ukraine Russia" --limit 3
```

**Output:**
```
Searching for: Ukraine Russia

Found 3 events:

Title: Russian Invasion of Ukraine
  Date: 2022-02-24
  Region: Eastern Europe
  Category: MILITARY
  Severity: CRITICAL
  Description: Large-scale Russian military invasion and occupation of Ukrainian territory...

Title: Russian Annexation of Crimea
  Date: 2014-03-01
  Region: Eastern Europe
  Category: MILITARY
  Severity: CRITICAL
  Description: Russian forces seized control of Crimea in March 2014...

Title: Ukraine Civil Unrest and Russian Intervention
  Date: 2014-02-21
  Region: Eastern Europe
  Category: MILITARY
  Severity: CRITICAL
  Description: Ukrainian government overthrow followed by Russian intervention...
```

---

## Example 5: List Military Events

```bash
$ python cli.py list --category MILITARY --limit 5
```

**Output:**
```
Events in category MILITARY:

[CRITICAL] Russian Invasion of Ukraine
  Region: Eastern Europe | Category: MILITARY
  Date: 2022-02-24

[CRITICAL] Russian Annexation of Crimea
  Region: Eastern Europe | Category: MILITARY
  Date: 2014-03-01

[CRITICAL] Russian Annexation of Crimea
  Region: Eastern Europe | Category: MILITARY
  Date: 2014-03-01

[HIGH] Russian Military Intervention in Syria
  Region: Middle East | Category: MILITARY
  Date: 2015-09-30

[CRITICAL] Ukraine Civil Unrest and Russian Intervention
  Region: Eastern Europe | Category: MILITARY
  Date: 2014-02-21
```

---

## Example 6: List Middle East Events

```bash
$ python cli.py list --region "Middle East" --limit 3
```

**Output:**
```
Events in region Middle East:

[HIGH] Russian Military Intervention in Syria
  Region: Middle East | Category: MILITARY
  Date: 2015-09-30

[HIGH] 2006 Lebanon-Israel War
  Region: Middle East | Category: MILITARY
  Date: 2006-07-12

[HIGH] International Sanctions on Iran
  Region: Middle East | Category: ECONOMIC
  Date: 2012-05-23
```

---

## Example 7: Classify and Brief a Cyber Event

```bash
$ python cli.py classify "Critical cyberattack on government infrastructure with power grid disruption"
```

**Output:**
```
Classifying event: Critical cyberattack on government infrastructure with power grid disruption
Text: Critical cyberattack on government infrastructure with power grid disruption...

Classification Results:
  Category: CYBER
  Severity: ROUTINE
  Confidence: 60.0%
  Keywords: cyberattack, infrastructure, critical, grid
  Reasoning: Matched 4 keywords: cyberattack, infrastructure, critical, grid
```

---

## Example 8: Brief with LLM Enhancement (requires API key)

```bash
$ export ANTHROPIC_API_KEY=sk-...
$ python cli.py classify \
  "Military mobilization near border with equipment deployment" \
  --use-llm
```

**Output (LLM-enhanced):**
```
Classifying event: Military mobilization near border with equipment deployment
Text: Military mobilization near border with equipment deployment...

Classification Results:
  Category: MILITARY
  Severity: ELEVATED
  Confidence: 92.0%
  Keywords: military, mobilization, equipment, deployment
  Reasoning: Clear indicators of military readiness increase with coordinated troop and 
             equipment movements. LLM classification
```

---

## Example 9: Full Pipeline - From Event to Brief

```bash
# 1. Classify the event
python cli.py classify \
  "Mass protests across capital city, government buildings occupied, security forces deployed"

# Output: POLITICAL / HIGH / 75%

# 2. Generate complete briefing
python cli.py brief \
  "Mass protests across capital city, government buildings occupied, security forces deployed" \
  --title "Political Uprising" \
  --region "Sub-Saharan Africa"

# Output: 7-section brief with historical precedents
```

---

## Example 10: Generate Brief for Humanitarian Crisis

```bash
$ python cli.py brief \
  "Refugee crisis with 500000 displaced civilians from conflict zone. Limited food and water supplies. \
International aid organizations requesting emergency funding." \
  --title "Humanitarian Emergency in Crisis Zone" \
  --region "Middle East"
```

**Output sections:**
- Executive Summary: Crisis statement
- Timeline: Event progression
- Key Actors: Humanitarian orgs, host nations, donors
- Escalation Signals: Growing needs, disease risk, security
- Historical Precedents: Similar refugee crises
- Implications: Regional destabilization risk
- Monitoring: OCHA, UNHCR, aid organization reports

---

## Tips for Best Results

1. **Be Specific**: Include region, actors, and specific details
   - Good: "Military mobilization near Ukraine-Russia border with 100000 troops"
   - Less good: "Military situation"

2. **Use Event Keywords**: Include relevant terminology
   - For military: "troops", "deployment", "exercise", "mobilization"
   - For cyber: "attack", "infrastructure", "breach", "disruption"
   - For humanitarian: "refugees", "displaced", "aid", "casualties"

3. **Set Region**: Helps with historical precedent matching
   - Use broad regions: "Eastern Europe", "Middle East", "South Asia"
   - Or specific: "Ukraine", "Syria", "Taiwan Strait"

4. **Save Output**: Use `--output` flag for important briefings
   ```bash
   python cli.py brief "..." --output "my_brief.md"
   ```

5. **Search First**: Find related events before briefing
   ```bash
   python cli.py search "Ukraine military"
   python cli.py brief "New event" --region "Eastern Europe"
   ```

---

## Integration Example: Bash Script

```bash
#!/bin/bash

# Monitor a geopolitical situation over 24 hours

EVENT="Military mobilization at border"
REGION="Eastern Europe"
INTERVAL=6  # hours

for i in {1..4}; do
    echo "=== Check $i at $(date) ==="
    python cli.py brief "$EVENT" \
        --region "$REGION" \
        --output "briefing_check_$i.md"
    
    if [ $i -lt 4 ]; then
        echo "Waiting $INTERVAL hours..."
        sleep $((INTERVAL * 3600))
    fi
done

echo "All briefings generated. Check briefing_check_*.md files."
```

---

For more details, see:
- `README.md` — Architecture and design
- `QUICKSTART.md` — Getting started
- `PROJECT_SUMMARY.txt` — Complete implementation details
- `EXAMPLE_BRIEF.md` — Full example brief output
