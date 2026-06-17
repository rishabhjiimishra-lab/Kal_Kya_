ELEMENTS = {
    "Aries": "fire",
    "Leo": "fire",
    "Sagittarius": "fire",
    "Taurus": "earth",
    "Virgo": "earth",
    "Capricorn": "earth",
    "Gemini": "air",
    "Libra": "air",
    "Aquarius": "air",
    "Cancer": "water",
    "Scorpio": "water",
    "Pisces": "water",
}

ELEMENT_MEANINGS = {
    "fire": "bold, expressive, action-oriented",
    "earth": "practical, steady, disciplined",
    "air": "analytical, communicative, idea-driven",
    "water": "intuitive, emotional, sensitive",
}


def placement(chart, name):
    return chart["planets"][name]


def house_sign(chart, house_number):
    return chart["houses"][str(house_number)]["sign"]


def placement_text(chart, name):
    item = placement(chart, name)
    return f"{name} in {item['sign']} in the {item['house']} house"


def elemental_style(sign):
    return ELEMENT_MEANINGS[ELEMENTS[sign]]


def personality_analysis(chart):
    asc = chart["ascendant"]
    sun = placement(chart, "Sun")
    moon = placement(chart, "Moon")
    mercury = placement(chart, "Mercury")

    return {
        "key_observations": [
            f"Ascendant is {asc['sign']}.",
            placement_text(chart, "Sun"),
            placement_text(chart, "Moon"),
            placement_text(chart, "Mercury"),
        ],
        "strengths": [
            f"{asc['sign']} rising gives a {elemental_style(asc['sign'])} first impression.",
            f"Sun in {sun['sign']} supports {elemental_style(sun['sign'])} self-expression.",
            f"Moon in {moon['sign']} gives emotional instincts that are {elemental_style(moon['sign'])}.",
        ],
        "weaknesses": [
            "You may overuse the strongest chart pattern when under pressure.",
            f"Moon in the {moon['house']} house can make emotional security a repeating life theme.",
        ],
        "communication_style": (
            f"Mercury in {mercury['sign']} in the {mercury['house']} house suggests "
            f"a {elemental_style(mercury['sign'])} communication style."
        ),
        "leadership_style": (
            f"Sun in the {sun['house']} house shows where confidence and leadership naturally develop."
        ),
    }


def career_analysis(chart):
    tenth_sign = house_sign(chart, 10)
    saturn = placement(chart, "Saturn")
    sun = placement(chart, "Sun")
    mars = placement(chart, "Mars")

    return {
        "key_observations": [
            f"10th house cusp is in {tenth_sign}.",
            placement_text(chart, "Saturn"),
            placement_text(chart, "Sun"),
            placement_text(chart, "Mars"),
        ],
        "best_career_paths": [
            f"Careers needing {elemental_style(tenth_sign)} qualities.",
            "Roles where responsibility, skill-building, and visible results matter.",
            "Technical or analytical work if Mercury/Saturn themes are repeatedly active.",
        ],
        "growth_pattern": (
            f"Saturn in {saturn['sign']} in the {saturn['house']} house points to slow, serious, "
            "compound growth through discipline."
        ),
        "challenges": [
            f"Mars in the {mars['house']} house can show where impatience or pressure appears.",
            "Career confidence grows when effort is structured instead of scattered.",
        ],
        "guidance": (
            f"Build your career through the 10th house {tenth_sign} style: "
            f"{elemental_style(tenth_sign)} execution."
        ),
    }


def relationship_analysis(chart):
    seventh_sign = house_sign(chart, 7)
    venus = placement(chart, "Venus")
    moon = placement(chart, "Moon")

    return {
        "key_observations": [
            f"7th house cusp is in {seventh_sign}.",
            placement_text(chart, "Venus"),
            placement_text(chart, "Moon"),
        ],
        "relationship_style": (
            f"Venus in {venus['sign']} in the {venus['house']} house suggests attraction through "
            f"{elemental_style(venus['sign'])} connection."
        ),
        "compatibility_insights": [
            f"Partners with {seventh_sign} qualities may feel significant.",
            f"Moon in {moon['sign']} needs emotional safety in a {elemental_style(moon['sign'])} way.",
        ],
        "marriage_indicators": (
            "Marriage themes are read from the 7th house, Venus, and Moon together; "
            f"your 7th house begins in {seventh_sign}."
        ),
    }


def finance_analysis(chart):
    second_sign = house_sign(chart, 2)
    eleventh_sign = house_sign(chart, 11)
    jupiter = placement(chart, "Jupiter")

    return {
        "key_observations": [
            f"2nd house cusp is in {second_sign}.",
            f"11th house cusp is in {eleventh_sign}.",
            placement_text(chart, "Jupiter"),
        ],
        "wealth_potential": (
            f"Jupiter in {jupiter['sign']} in the {jupiter['house']} house shows where expansion "
            "and opportunity may appear."
        ),
        "saving_habits": (
            f"2nd house in {second_sign} suggests money habits work best through "
            f"{elemental_style(second_sign)} choices."
        ),
        "financial_opportunities": [
            f"11th house in {eleventh_sign} can bring gains through {elemental_style(eleventh_sign)} networks.",
            "Long-term wealth improves when Jupiter opportunities are paired with Saturn discipline.",
        ],
    }


def answer_question(chart, question):
    q = question.strip() or "What does my chart say?"
    lower_q = q.lower()

    if any(word in lower_q for word in ["career", "job", "software", "engineering", "success"]):
        focus = career_analysis(chart)
        final = focus["guidance"]
        guidance = [
            "Build proof through projects and consistent practice.",
            "Use Saturn for discipline and Mars for daily execution.",
            "Choose a path where the 10th house style can become visible."
        ]
    elif any(word in lower_q for word in ["love", "relationship", "marriage", "partner"]):
        focus = relationship_analysis(chart)
        final = focus["relationship_style"]
        guidance = [
            "Notice emotional compatibility before making promises.",
            "Use Venus to understand attraction and the 7th house to understand partnership.",
        ]
    elif any(word in lower_q for word in ["money", "finance", "wealth", "income"]):
        focus = finance_analysis(chart)
        final = focus["wealth_potential"]
        guidance = [
            "Track spending through the 2nd house pattern.",
            "Grow income through 11th house networks and Jupiter opportunities.",
        ]
    else:
        focus = personality_analysis(chart)
        final = focus["leadership_style"]
        guidance = [
            "Start from Ascendant, Sun, and Moon before judging one placement alone.",
            "Use the house placement to make the sign meaning practical.",
        ]

    return {
        "question": q,
        "key_observations": focus["key_observations"],
        "reasoning": [
            "The answer is based on exact Swiss Ephemeris chart placements.",
            "Each placement is interpreted as planet plus sign plus house.",
            "The final guidance is selected from the area most related to the question.",
        ],
        "final_insight": final,
        "guidance": guidance,
    }


def run_astrology_agent(chart, question=""):
    return {
        "agent": "Swiss Ephemeris Powered AI Astrologer",
        "workflow": [
            "Birth data received.",
            "Swiss Ephemeris calculated planets, Ascendant, and houses.",
            "Degrees converted into zodiac signs.",
            "Planets mapped into houses.",
            "AI reasoning layer generated personalized analysis.",
        ],
        "tool_calls": [
            {"tool": "Swiss Ephemeris planetary longitudes", "status": "completed"},
            {"tool": "Swiss Ephemeris house cusps", "status": "completed"},
            {"tool": "Ascendant calculation", "status": "completed"},
            {"tool": "Planet-sign-house reasoning", "status": "completed"},
        ],
        "chart": chart,
        "analysis": {
            "personality": personality_analysis(chart),
            "career": career_analysis(chart),
            "relationships": relationship_analysis(chart),
            "finance": finance_analysis(chart),
        },
        "chat_answer": answer_question(chart, question),
    }


def personality_reading(planets):
    sun = planets["Sun"]
    moon = planets["Moon"]
    mercury = planets["Mercury"]

    return {
        "summary": f"Sun in {sun['sign']}, Moon in {moon['sign']}, Mercury in {mercury['sign']}.",
        "sun": f"Your core personality carries {sun['sign']} energy.",
        "moon": f"Your emotions and instincts are influenced by {moon['sign']}.",
        "mercury": f"Your thinking and communication style reflects {mercury['sign']}.",
    }
