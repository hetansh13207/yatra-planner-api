import asyncio

from fastapi import APIRouter, HTTPException
from model import TravelRequestModel
from services.weather import fetch_weather
from services.places import fetch_places
from services.currency import fetch_currency_rates

router = APIRouter(
    prefix="/plan",
    tags=["Travel Plan"],
)

@router.post("/")
async def create_travel_plan(
    travel_request: TravelRequestModel,
):
    """Aggregate Weather, Currency, and Places data into a single travel plan."""

    trip_days = (travel_request.end_date - travel_request.start_date).days + 1
    
    if travel_request.start_date > travel_request.end_date:
        raise HTTPException(status_code=400, detail="Start date must be before end date")

    if trip_days < 1:
        raise HTTPException(status_code=400, detail="Trip must be at least 1 day long")

    if trip_days > 14:
        raise HTTPException(status_code=400, detail="Trip must be at most 14 days long")

    # Here, you would typically call the services to aggregate the travel data (Weather, Currency, Places) based on the travel_request parameters.

    # Weather Data, Currency Rates, and Places data would be fetched and aggregated into a single response.
    weather_data, places_data, currency_rates = await asyncio.gather(
        fetch_weather(
            destination=travel_request.destination,
            start_date=travel_request.start_date,
            end_date=travel_request.end_date,
        ),
        fetch_places(travel_request.destination),
        fetch_currency_rates(travel_request.base_currency)
    )
    return {
        "message": "Travel plan created successfully",
        "weather_data": weather_data,
        "places_data": places_data,
        "currency_rates": currency_rates,
    }



