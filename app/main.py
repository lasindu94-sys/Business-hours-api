from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import Optional
from app.data import BUSINESS_HOURS
from app.models import BusinessHoursResponse, BusinessListResponse
from app.utils import get_current_status

app = FastAPI(
    title="Business Hours API",
    description="Get standard business hours for common business types like restaurants, banks, pharmacies, and more.",
    version="1.0.0",
    contact={
        "name": "Business Hours API Support",
        "email": "support@yourdomain.com"
    }
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/", tags=["Info"])
def root():
    return {
        "name": "Business Hours API",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "list_types": "/business-types",
            "get_hours": "/hours/{business_type}",
            "check_status": "/status/{business_type}"
        }
    }


@app.get("/business-types", response_model=BusinessListResponse, tags=["Business Types"])
def list_business_types(
    category: Optional[str] = Query(None, description="Filter by category (e.g. food, finance, health)")
):
    """
    Returns a list of all supported business types.
    Optionally filter by category.
    """
    types = []
    for key, val in BUSINESS_HOURS.items():
        if category is None or val.get("category", "").lower() == category.lower():
            types.append({
                "type": key,
                "label": val["label"],
                "category": val.get("category", "general")
            })

    if category and not types:
        raise HTTPException(status_code=404, detail=f"No business types found for category '{category}'")

    return {"count": len(types), "business_types": types}


@app.get("/hours/{business_type}", response_model=BusinessHoursResponse, tags=["Hours"])
def get_business_hours(
    business_type: str,
    country: Optional[str] = Query("US", description="Country code (default: US). Currently supports: US, UK, AU")
):
    """
    Returns the standard business hours for a given business type.
    Includes hours for each day of the week.
    """
    key = business_type.lower().replace("-", "_")
    if key not in BUSINESS_HOURS:
        raise HTTPException(
            status_code=404,
            detail=f"Business type '{business_type}' not found. Call /business-types to see all supported types."
        )

    data = BUSINESS_HOURS[key]
    country_hours = data.get("hours_by_country", {}).get(country.upper(), data["hours"])

    return {
        "business_type": key,
        "label": data["label"],
        "category": data.get("category", "general"),
        "country": country.upper(),
        "hours": country_hours,
        "notes": data.get("notes", ""),
        "timezone_note": "Hours are in local time. Always verify with the specific location."
    }


@app.get("/status/{business_type}", tags=["Status"])
def check_open_status(
    business_type: str,
    day: str = Query(..., description="Day of week (e.g. monday, tuesday)"),
    time: str = Query(..., description="Time in HH:MM 24hr format (e.g. 14:30)"),
    country: Optional[str] = Query("US", description="Country code (default: US)")
):
    """
    Check if a business type is typically open at a given day and time.
    """
    key = business_type.lower().replace("-", "_")
    if key not in BUSINESS_HOURS:
        raise HTTPException(
            status_code=404,
            detail=f"Business type '{business_type}' not found."
        )

    data = BUSINESS_HOURS[key]
    country_hours = data.get("hours_by_country", {}).get(country.upper(), data["hours"])
    day_lower = day.lower()

    if day_lower not in country_hours:
        raise HTTPException(status_code=400, detail=f"Invalid day '{day}'. Use full day name e.g. monday.")

    day_schedule = country_hours[day_lower]
    is_open, message = get_current_status(day_schedule, time)

    return {
        "business_type": key,
        "label": data["label"],
        "country": country.upper(),
        "day": day_lower,
        "time_checked": time,
        "is_open": is_open,
        "message": message,
        "schedule": day_schedule
    }
