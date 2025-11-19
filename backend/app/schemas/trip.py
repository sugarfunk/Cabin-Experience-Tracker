"""
Pydantic schemas for Trip model
"""
from typing import Optional, List
from datetime import date, datetime
from pydantic import BaseModel, Field

from app.models.trip import TripStatus


class TripBase(BaseModel):
    """Base trip schema"""
    name: Optional[str] = Field(None, max_length=255)
    planned_checkin: Optional[date] = None
    planned_checkout: Optional[date] = None
    status: TripStatus = TripStatus.WISHLIST
    estimated_cost: Optional[float] = Field(None, ge=0)
    budget_notes: Optional[str] = None
    itinerary: Optional[dict] = None
    packing_list: Optional[dict] = None
    notes: Optional[str] = None
    booking_confirmation: Optional[str] = Field(None, max_length=100)
    booking_platform: Optional[str] = Field(None, max_length=100)
    booking_url: Optional[str] = None
    companions: Optional[dict] = None


class TripCreate(TripBase):
    """Schema for creating a trip"""
    cabin_id: int


class TripUpdate(BaseModel):
    """Schema for updating a trip (all fields optional)"""
    name: Optional[str] = Field(None, max_length=255)
    planned_checkin: Optional[date] = None
    planned_checkout: Optional[date] = None
    actual_checkin: Optional[date] = None
    actual_checkout: Optional[date] = None
    status: Optional[TripStatus] = None
    estimated_cost: Optional[float] = Field(None, ge=0)
    actual_cost: Optional[float] = Field(None, ge=0)
    budget_notes: Optional[str] = None
    itinerary: Optional[dict] = None
    packing_list: Optional[dict] = None
    notes: Optional[str] = None
    booking_confirmation: Optional[str] = Field(None, max_length=100)
    booking_platform: Optional[str] = Field(None, max_length=100)
    booking_url: Optional[str] = None
    companions: Optional[dict] = None


class TripResponse(TripBase):
    """Schema for trip response"""
    id: int
    cabin_id: int
    actual_checkin: Optional[date] = None
    actual_checkout: Optional[date] = None
    actual_cost: Optional[float] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    # Related data counts
    activity_count: int = 0
    photo_count: int = 0

    class Config:
        from_attributes = True


class TripListResponse(BaseModel):
    """Lightweight trip response for lists"""
    id: int
    cabin_id: int
    cabin_name: Optional[str] = None
    name: Optional[str] = None
    status: TripStatus
    planned_checkin: Optional[date] = None
    planned_checkout: Optional[date] = None
    estimated_cost: Optional[float] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ActivityLogCreate(BaseModel):
    """Schema for creating an activity log"""
    activity_type: str = Field(..., regex="^(hike|run|restaurant|town_visit|waterfall|scenic_drive|wildlife|fishing|biking|shopping|brewery|winery|attraction|other)$")
    name: str = Field(..., min_length=1, max_length=255)
    date: Optional[date] = None
    rating: Optional[float] = Field(None, ge=1, le=5)
    location: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None
    distance: Optional[float] = Field(None, ge=0)  # miles
    elevation_gain: Optional[int] = Field(None, ge=0)  # feet
    duration: Optional[int] = Field(None, ge=0)  # minutes
    difficulty: Optional[str] = Field(None, regex="^(easy|moderate|hard|strenuous)$")
    notes: Optional[str] = None
    would_recommend: bool = True
    would_repeat: bool = True
    external_url: Optional[str] = None
    metadata: Optional[dict] = None


class ActivityLogUpdate(BaseModel):
    """Schema for updating an activity log"""
    activity_type: Optional[str] = Field(None, regex="^(hike|run|restaurant|town_visit|waterfall|scenic_drive|wildlife|fishing|biking|shopping|brewery|winery|attraction|other)$")
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    date: Optional[date] = None
    rating: Optional[float] = Field(None, ge=1, le=5)
    location: Optional[str] = Field(None, max_length=255)
    address: Optional[str] = None
    distance: Optional[float] = Field(None, ge=0)
    elevation_gain: Optional[int] = Field(None, ge=0)
    duration: Optional[int] = Field(None, ge=0)
    difficulty: Optional[str] = Field(None, regex="^(easy|moderate|hard|strenuous)$")
    notes: Optional[str] = None
    would_recommend: Optional[bool] = None
    would_repeat: Optional[bool] = None
    external_url: Optional[str] = None
    metadata: Optional[dict] = None


class ActivityLogResponse(BaseModel):
    """Schema for activity log response"""
    id: int
    trip_id: int
    activity_type: str
    name: str
    date: Optional[date] = None
    rating: Optional[float] = None
    location: Optional[str] = None
    address: Optional[str] = None
    distance: Optional[float] = None
    elevation_gain: Optional[int] = None
    duration: Optional[int] = None
    difficulty: Optional[str] = None
    notes: Optional[str] = None
    would_recommend: bool = True
    would_repeat: bool = True
    external_url: Optional[str] = None
    metadata: Optional[dict] = None

    class Config:
        from_attributes = True
