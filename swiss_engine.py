import swisseph as swe
from datetime import datetime

def get_planets(year, month, day, hour):

    jd = swe.julday(year, month, day, hour)

    planets = {
        "Sun": swe.SUN,
        "Moon": swe.MOON,
        "Mercury": swe.MERCURY,
        "Venus": swe.VENUS,
        "Mars": swe.MARS,
        "Jupiter": swe.JUPITER,
        "Saturn": swe.SATURN
    }

    result = {}

    for name, planet in planets.items():
        pos = swe.calc_ut(jd, planet)
        degree = pos[0][0]

        result[name] = degree

    return result


data = get_planets(2001, 8, 15, 10.5)
print(data)