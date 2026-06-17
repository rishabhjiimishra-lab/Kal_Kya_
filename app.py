from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel, Field

from astrology_agent import run_astrology_agent
from database import init_db, list_readings, save_reading
from swiss_engine import get_birth_chart


app = FastAPI(title="Astro AI")
templates = Jinja2Templates(directory="templates")

app.mount("/static", StaticFiles(directory="static"), name="static")


class BirthRequest(BaseModel):
    name: str = "Demo User"
    year: int = 2001
    month: int = Field(default=8, ge=1, le=12)
    day: int = Field(default=15, ge=1, le=31)
    hour: float = Field(default=10.5, ge=0, lt=24)
    place_name: str = "New Delhi, India"
    latitude: float = Field(default=28.6139, ge=-90, le=90)
    longitude: float = Field(default=77.2090, ge=-180, le=180)
    timezone_offset: float = 5.5
    question: str = "Will I succeed in software engineering?"


@app.on_event("startup")
async def startup():
    init_db()


@app.get("/")
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request},
    )


@app.get("/chart")
async def chart_demo():
    return get_birth_chart(
        2001,
        8,
        15,
        10.5,
        28.6139,
        77.2090,
        5.5,
    )


@app.post("/chart")
async def chart(request: BirthRequest):
    return get_birth_chart(
        request.year,
        request.month,
        request.day,
        request.hour,
        request.latitude,
        request.longitude,
        request.timezone_offset,
    )


@app.get("/agent")
async def agent_demo():
    chart_data = get_birth_chart(
        2001,
        8,
        15,
        10.5,
        28.6139,
        77.2090,
        5.5,
    )

    return run_astrology_agent(
        chart_data,
        "Will I succeed in software engineering?",
    )


@app.post("/agent")
async def agent(request: BirthRequest):
    birth_data = request.model_dump()
    chart_data = get_birth_chart(
        request.year,
        request.month,
        request.day,
        request.hour,
        request.latitude,
        request.longitude,
        request.timezone_offset,
    )
    result = run_astrology_agent(chart_data, request.question)
    reading_id = save_reading(
        request.name,
        request.place_name,
        birth_data,
        result,
    )

    return {
        "reading_id": reading_id,
        **result,
    }


@app.get("/history")
async def history():
    return {
        "readings": list_readings(),
    }
