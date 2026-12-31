# Yatra Planner API

An asynchronous travel planning backend built with FastAPI. It combines weather forecasts, currency exchange rates and sample tourist attractions into a single response, with an alternative Server-Sent Events (SSE) endpoint for progressive results.

Developed as an educational project while learning FastAPI.

## Features

- Concurrent data aggregation using `asyncio.gather()`
- Weather information from WeatherAPI
- Currency exchange rates from ExchangeRate-API
- Built-in sample attractions for Manali, Goa and Jaipur
- Server-Sent Events (SSE) for streaming travel data
- In-memory caching for weather and currency data with a one-hour TTL
- Pydantic request validation and interactive Swagger documentation

## Tech Stack

Python 3.13, FastAPI, Uvicorn, Pydantic, HTTPX, asyncio, python-dotenv and SSE.

## Project Structure

```text
yatra-app/
├── app/
│   ├── main.py
│   ├── model.py
│   ├── routes/
│   │   ├── planner.py
│   │   └── stream.py
│   └── services/
│       ├── cache.py
│       ├── currency.py
│       ├── places.py
│       └── weather.py
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### 1. Clone and install

```powershell
git clone https://github.com/hetansh13207/yatra-planner-api.git
cd yatra-planner-api
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

On macOS or Linux, activate the environment with `source venv/bin/activate`.

### 2. Configure API keys

Obtain keys from [WeatherAPI](https://www.weatherapi.com/) and [ExchangeRate-API](https://www.exchangerate-api.com/).

Copy `.env.example` to `.env` in the project root and add your own credentials:

```env
WEATHERAPI_API_KEY=your_weather_api_key
EXCHANGE_RATE_API_KEY=your_exchange_rate_api_key
```

Never commit the `.env` file.

### 3. Start the server

```bash
python -m uvicorn main:app --app-dir app --reload
```

Open http://127.0.0.1:8000/docs.

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| GET | `/` | Application information |
| POST | `/plan/` | Returns aggregated weather, attractions and exchange rates |
| POST | `/stream/plan` | Streams progress and results as Server-Sent Events |

### Example request

Send the following JSON body to either POST endpoint. Replace both date placeholders with valid ISO dates within your WeatherAPI forecast horizon (for a simple first test, use today's date for both).

```json
{
  "destination": "Goa",
  "start_date": "YYYY-MM-DD",
  "end_date": "YYYY-MM-DD",
  "base_currency": "INR"
}
```

The planner accepts trips of 1–14 days. The actual weather data returned depends on the provider's forecast availability and subscription. The current weather request does not guarantee full multi-day coverage.

Use Swagger UI for the aggregated endpoint. To view streaming events as they arrive, use an SSE-capable HTTP client or `curl` with buffering disabled (`-N`) and a POST request with the same JSON body.

## Notes

- The attractions are sample data defined locally, not live listings or verified prices.
- The cache is stored in process memory and is cleared when the server restarts; no external database, Redis or Docker is required.
- The project aggregates travel data; it does not generate day-by-day itineraries or use an LLM.
- External API availability and usage limits depend on the user's provider account.

Stop the application using Ctrl+C.
