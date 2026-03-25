"""Pre-loaded historical events for pattern matching."""

from datetime import datetime

from models import EventCategory, SeverityLevel, StoredEvent


def get_seed_events() -> list[StoredEvent]:
    """Return authentic historical events as StoredEvent objects."""
    return [
        # 2008: Georgia-Russia Conflict
        StoredEvent(
            id="hist_georgia_2008_01",
            title="Georgia-Russia Military Conflict",
            description="Armed conflict in South Ossetia and Abkhazia. Georgian military operations followed by Russian military intervention. Resulted in ceasefire after 5 days.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Caucasus",
            timestamp=datetime(2008, 8, 7),
            actors=["Georgia", "Russia", "South Ossetia"],
            keywords=["military conflict", "invasion", "deployment", "ceasefire"],
        ),
        # 2014: Crimea Annexation
        StoredEvent(
            id="hist_crimea_2014_01",
            title="Russian Annexation of Crimea",
            description="Russian forces seized control of Crimea in March 2014. Followed by referendum disputed by international community. Led to international sanctions and ongoing tensions.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Eastern Europe",
            timestamp=datetime(2014, 3, 1),
            actors=["Russia", "Ukraine", "Crimea"],
            keywords=["annexation", "military", "referendum", "sanctions"],
        ),
        # 2014: Ukraine Crisis
        StoredEvent(
            id="hist_ukraine_2014_01",
            title="Ukraine Civil Unrest and Russian Intervention",
            description="Ukrainian government overthrow followed by Russian intervention in eastern Ukraine. Formation of Donetsk and Luhansk 'People's Republics'. International diplomatic tensions.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Eastern Europe",
            timestamp=datetime(2014, 2, 21),
            actors=["Ukraine", "Russia", "EU", "USA"],
            keywords=["military", "intervention", "uprising", "sanctions"],
        ),
        # 2016: South China Sea Tensions
        StoredEvent(
            id="hist_scs_2016_01",
            title="South China Sea Territorial Disputes",
            description="International Court of Arbitration ruled against China's territorial claims. China rejected ruling. Increased naval presence and military exercises by multiple actors.",
            category=EventCategory.DIPLOMATIC,
            severity=SeverityLevel.HIGH,
            region="South China Sea",
            timestamp=datetime(2016, 7, 12),
            actors=["China", "Philippines", "Vietnam", "USA", "Japan"],
            keywords=["territorial", "dispute", "military exercise", "naval"],
        ),
        # 2015: Syria Russian Intervention
        StoredEvent(
            id="hist_syria_2015_01",
            title="Russian Military Intervention in Syria",
            description="Russia launched airstrikes against multiple groups in Syria. Established military bases. Significantly shifted military balance in civil war.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Middle East",
            timestamp=datetime(2015, 9, 30),
            actors=["Russia", "Syria", "ISIS", "USA", "Coalition"],
            keywords=["military intervention", "airstrikes", "bases", "deployment"],
        ),
        # 2011: Arab Spring - Tunisia
        StoredEvent(
            id="hist_tunisia_2011_01",
            title="Tunisian Revolution",
            description="Mass protests led to overthrow of President Ben Ali. First successful uprising of Arab Spring. Led to new constitution and elections.",
            category=EventCategory.POLITICAL,
            severity=SeverityLevel.HIGH,
            region="North Africa",
            timestamp=datetime(2011, 1, 14),
            actors=["Tunisia", "Civil Society"],
            keywords=["protest", "uprising", "revolution", "government change"],
        ),
        # 2011: Libya Intervention
        StoredEvent(
            id="hist_libya_2011_01",
            title="NATO Intervention in Libya",
            description="NATO airstrikes and no-fly zone established following Libyan civil war. Resulted in fall of Gaddafi regime. Led to state collapse.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="North Africa",
            timestamp=datetime(2011, 3, 19),
            actors=["NATO", "Libya", "France", "UK", "USA"],
            keywords=["military intervention", "airstrikes", "regime change", "civil war"],
        ),
        # 2003: Iraq War
        StoredEvent(
            id="hist_iraq_2003_01",
            title="Invasion of Iraq",
            description="US-led coalition invasion of Iraq. Overthrew Saddam Hussein regime. Led to prolonged instability and regional conflicts.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Middle East",
            timestamp=datetime(2003, 3, 20),
            actors=["USA", "UK", "Iraq", "Coalition"],
            keywords=["invasion", "military operation", "regime change", "armed forces"],
        ),
        # 2001: Afghanistan Invasion
        StoredEvent(
            id="hist_afghanistan_2001_01",
            title="US-Led Invasion of Afghanistan",
            description="NATO-led invasion following 9/11 attacks. Overthrew Taliban regime. Longest US military engagement. Taliban regained control in 2021.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="South Asia",
            timestamp=datetime(2001, 10, 7),
            actors=["USA", "NATO", "Afghanistan", "Taliban"],
            keywords=["invasion", "military operation", "deployment", "armed forces"],
        ),
        # 2006: Lebanon-Israel Conflict
        StoredEvent(
            id="hist_lebanon_2006_01",
            title="2006 Lebanon-Israel War",
            description="34-day conflict between Israel and Hezbollah in Lebanon. Resulted in ceasefire and UN peacekeeping deployment. Significant civilian casualties.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.HIGH,
            region="Middle East",
            timestamp=datetime(2006, 7, 12),
            actors=["Israel", "Lebanon", "Hezbollah"],
            keywords=["military conflict", "casualties", "armed forces", "ceasefire"],
        ),
        # 2008: Georgia Cyberattacks
        StoredEvent(
            id="hist_georgia_2008_cyber",
            title="Cyberattacks During Georgia Conflict",
            description="Coordinated cyberattacks targeted Georgia's government and media during military conflict. Attributed to pro-Russian groups.",
            category=EventCategory.CYBER,
            severity=SeverityLevel.HIGH,
            region="Eastern Europe",
            timestamp=datetime(2008, 8, 7),
            actors=["Russia", "Georgia"],
            keywords=["cyberattack", "infrastructure", "military conflict"],
        ),
        # 2010: Haiti Earthquake
        StoredEvent(
            id="hist_haiti_2010_01",
            title="Haiti Earthquake Disaster",
            description="Magnitude 7.0 earthquake struck near Port-au-Prince. Resulted in ~230,000 deaths and widespread displacement. Triggered international humanitarian response.",
            category=EventCategory.HUMANITARIAN,
            severity=SeverityLevel.CRITICAL,
            region="Americas",
            timestamp=datetime(2010, 1, 12),
            actors=["Haiti", "International Community"],
            keywords=["natural disaster", "earthquake", "humanitarian crisis", "casualties"],
        ),
        # 2011: Japan Tsunami
        StoredEvent(
            id="hist_japan_2011_01",
            title="Japan Earthquake and Tsunami",
            description="Magnitude 9.0 earthquake and resulting tsunami caused ~20,000 deaths. Damaged Fukushima nuclear plant. Major economic and humanitarian disaster.",
            category=EventCategory.ENVIRONMENTAL,
            severity=SeverityLevel.CRITICAL,
            region="East Asia",
            timestamp=datetime(2011, 3, 11),
            actors=["Japan"],
            keywords=["natural disaster", "tsunami", "earthquake", "nuclear disaster"],
        ),
        # 2017: Qatar Blockade
        StoredEvent(
            id="hist_qatar_2017_01",
            title="Qatar Diplomatic Crisis",
            description="Multiple Arab nations imposed blockade on Qatar over alleged support for terrorism. Lasted 3.5 years. Led to regional tensions and diplomatic isolation.",
            category=EventCategory.DIPLOMATIC,
            severity=SeverityLevel.HIGH,
            region="Middle East",
            timestamp=datetime(2017, 6, 5),
            actors=["Saudi Arabia", "UAE", "Bahrain", "Egypt", "Qatar"],
            keywords=["blockade", "sanctions", "diplomatic crisis", "accusation"],
        ),
        # 2019: Hong Kong Protests
        StoredEvent(
            id="hist_hk_2019_01",
            title="Hong Kong Pro-Democracy Protests",
            description="Months of protests against extradition bill. Escalated into broader pro-democracy movement. Led to national security law in 2020.",
            category=EventCategory.POLITICAL,
            severity=SeverityLevel.HIGH,
            region="East Asia",
            timestamp=datetime(2019, 3, 31),
            actors=["Hong Kong", "China", "Protesters"],
            keywords=["protest", "demonstration", "political unrest", "government"],
        ),
        # 2022: Russian Invasion of Ukraine
        StoredEvent(
            id="hist_ukraine_2022_01",
            title="Russian Invasion of Ukraine",
            description="Large-scale Russian military invasion and occupation of Ukrainian territory. Sparked humanitarian crisis and international sanctions. Ongoing conflict.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="Eastern Europe",
            timestamp=datetime(2022, 2, 24),
            actors=["Russia", "Ukraine", "NATO", "EU", "USA"],
            keywords=["invasion", "military", "occupation", "sanctions", "war"],
        ),
        # 2023: Turkey-Syria Earthquake
        StoredEvent(
            id="hist_turkey_2023_01",
            title="Turkey-Syria Earthquake Disaster",
            description="Magnitude 7.8 earthquake killed ~50,000+ people across Turkey and Syria. Major humanitarian crisis. Hampered by Syrian civil war.",
            category=EventCategory.HUMANITARIAN,
            severity=SeverityLevel.CRITICAL,
            region="Middle East",
            timestamp=datetime(2023, 2, 6),
            actors=["Turkey", "Syria", "International Community"],
            keywords=["earthquake", "natural disaster", "humanitarian crisis", "casualties"],
        ),
        # 2012: Iran Nuclear Program
        StoredEvent(
            id="hist_iran_2012_01",
            title="International Sanctions on Iran",
            description="UN, US, and EU imposed comprehensive sanctions on Iran over nuclear program. Aimed at limiting uranium enrichment. Led to JCPOA negotiations.",
            category=EventCategory.ECONOMIC,
            severity=SeverityLevel.HIGH,
            region="Middle East",
            timestamp=datetime(2012, 5, 23),
            actors=["Iran", "USA", "EU", "UN", "China", "Russia"],
            keywords=["sanctions", "nuclear", "economic", "international pressure"],
        ),
        # 2011: Libyan Civil War
        StoredEvent(
            id="hist_libya_2011_civil",
            title="Libyan Civil War Escalation",
            description="Armed rebellion against Gaddafi government spread across Libya. International coalition intervened with airstrikes. Led to regime collapse.",
            category=EventCategory.MILITARY,
            severity=SeverityLevel.CRITICAL,
            region="North Africa",
            timestamp=datetime(2011, 2, 15),
            actors=["Libya", "Gaddafi Forces", "Rebels", "NATO"],
            keywords=["civil war", "armed rebellion", "military intervention"],
        ),
        # 2015: European Migrant Crisis
        StoredEvent(
            id="hist_europe_2015_migrant",
            title="European Migrant and Refugee Crisis",
            description="Surge of Syrian and other refugees to Europe. Border disputes and political tensions. Led to Schengen restrictions and border controls.",
            category=EventCategory.HUMANITARIAN,
            severity=SeverityLevel.HIGH,
            region="Europe",
            timestamp=datetime(2015, 6, 1),
            actors=["EU", "Syria", "Middle East", "Refugees"],
            keywords=["refugee crisis", "migration", "humanitarian", "border"],
        ),
    ]
