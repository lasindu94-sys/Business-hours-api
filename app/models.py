from pydantic import BaseModel
from typing import Optional, List, Dict, Any


class DaySchedule(BaseModel):
    open: Optional[str]
    close: Optional[str]
    closed: bool


class BusinessTypeItem(BaseModel):
    type: str
    label: str
    category: str


class BusinessListResponse(BaseModel):
    count: int
    business_types: List[BusinessTypeItem]


class BusinessHoursResponse(BaseModel):
    business_type: str
    label: str
    category: str
    country: str
    hours: Dict[str, Any]
    notes: str
    timezone_note: str
