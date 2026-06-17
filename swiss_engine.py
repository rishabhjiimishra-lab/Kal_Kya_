from datetime import datetime, timedelta

import swisseph as swe


SIGNS = [
    "Aries",
    "Taurus",
    "Gemini",
    "Cancer",
    "Leo",
    "Virgo",
    "Libra",
    "Scorpio",
    "Sagittarius",
    "Capricorn",
    "Aquarius",
    "Pisces",
]

PLANETS = {
    "Sun": swe.SUN,
    "Moon": swe.MOON,
    "Mercury": swe.MERCURY,
    "Venus": swe.VENUS,
    "Mars": swe.MARS,
    "Jupiter": swe.JUPITER,
    "Saturn": swe.SATURN,
    "Uranus": swe.URANUS,
    "Neptune": swe.NEPTUNE,
    "Pluto": swe.PLUTO,
    "North Node": swe.TRUE_NODE,
}


def normalize_degree(degree):
    return degree % 360


def degree_to_sign(degree):
    return SIGNS[int(normalize_degree(degree) // 30)]


def degree_in_house(degree, start, end):
    degree = normalize_degree(degree)
    start = normalize_degree(start)
    end = normalize_degree(end)

    if start <= end:
        return start <= degree < end

    return degree >= start or degree < end


def degree_to_house(degree, cusps):
    for index, start in enumerate(cusps):
        end = cusps[(index + 1) % len(cusps)]
        if degree_in_house(degree, start, end):
            return index + 1

    return 12


def local_time_to_utc(year, month, day, hour, timezone_offset):
    whole_hour = int(hour)
    minutes = int(round((hour - whole_hour) * 60))
    local_dt = datetime(year, month, day, whole_hour, minutes)
    utc_dt = local_dt - timedelta(hours=timezone_offset)
    utc_hour = utc_dt.hour + (utc_dt.minute / 60)

    return utc_dt.year, utc_dt.month, utc_dt.day, utc_hour


def build_house_data(cusps):
    houses = {}

    for index, degree in enumerate(cusps, start=1):
        houses[str(index)] = {
            "cusp_degree": round(normalize_degree(degree), 2),
            "sign": degree_to_sign(degree),
        }

    return houses


def get_birth_chart(
    year,
    month,
    day,
    hour,
    latitude,
    longitude,
    timezone_offset=5.5,
    house_system="P",
):
    utc_year, utc_month, utc_day, utc_hour = local_time_to_utc(
        year,
        month,
        day,
        hour,
        timezone_offset,
    )
    jd = swe.julday(utc_year, utc_month, utc_day, utc_hour)
    cusps, ascmc = swe.houses(jd, latitude, longitude, house_system.encode("ascii"))
    ascendant = normalize_degree(ascmc[0])

    planets = {}

    for name, planet in PLANETS.items():
        position = swe.calc_ut(jd, planet)
        degree = normalize_degree(position[0][0])

        planets[name] = {
            "degree": round(degree, 2),
            "sign": degree_to_sign(degree),
            "house": degree_to_house(degree, cusps),
        }

    return {
        "input": {
            "date": f"{year:04d}-{month:02d}-{day:02d}",
            "local_hour": hour,
            "timezone_offset": timezone_offset,
            "latitude": latitude,
            "longitude": longitude,
            "house_system": house_system,
        },
        "julian_day_ut": round(jd, 5),
        "ascendant": {
            "degree": round(ascendant, 2),
            "sign": degree_to_sign(ascendant),
            "house": 1,
        },
        "houses": build_house_data(cusps),
        "planets": planets,
    }


def get_planet_positions(year, month, day, hour):
    chart = get_birth_chart(year, month, day, hour, 28.6139, 77.2090, 5.5)
    return chart["planets"]


if __name__ == "__main__":
    data = get_birth_chart(2001, 8, 15, 10.5, 28.6139, 77.2090, 5.5)
    print(data)
