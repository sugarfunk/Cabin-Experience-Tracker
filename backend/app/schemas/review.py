"""
Pydantic schemas for Review and Rating models
"""
from typing import Optional, List
from datetime import date, datetime
from pydantic import BaseModel, Field

from app.models.rating import RatingCategory


class RatingCreate(BaseModel):
    """Schema for creating a rating"""
    category: RatingCategory
    score: float = Field(..., ge=1, le=5, description="Rating score from 1-5")
    notes: Optional[str] = None


class RatingResponse(BaseModel):
    """Schema for rating response"""
    id: int
    review_id: int
    category: RatingCategory
    score: float
    notes: Optional[str] = None

    class Config:
        from_attributes = True


class ReviewBase(BaseModel):
    """Base review schema"""
    checkin_date: date
    checkout_date: date
    season: Optional[str] = Field(None, regex="^(spring|summer|fall|winter)$")
    weather: Optional[str] = None
    companions: List[str] = Field(default_factory=list)
    trip_purpose: List[str] = Field(default_factory=list)
    overall_rating: float = Field(..., ge=1, le=5)
    would_return: str = Field(..., regex="^(yes|no|maybe)$")
    would_recommend: bool = True
    title: Optional[str] = Field(None, max_length=255)
    summary: Optional[str] = None
    detailed_review: Optional[str] = None
    pros: List[str] = Field(default_factory=list)
    cons: List[str] = Field(default_factory=list)
    memorable_moments: Optional[str] = None
    things_to_know: Optional[str] = None
    what_to_bring: Optional[str] = None
    best_time_to_visit: Optional[str] = Field(None, max_length=100)
    local_tips: Optional[str] = None
    improvements_needed: Optional[str] = None
    why_return_or_not: Optional[str] = None
    best_season_for_return: Optional[str] = Field(None, regex="^(spring|summer|fall|winter)$")
    what_would_make_us_return: Optional[str] = None
    price_per_night: Optional[float] = Field(None, ge=0)
    cleaning_fee: Optional[float] = Field(None, ge=0)
    other_fees: Optional[float] = Field(None, ge=0)
    total_cost: Optional[float] = Field(None, ge=0)
    nights_stayed: Optional[int] = Field(None, ge=1)


class ReviewCreate(ReviewBase):
    """Schema for creating a review"""
    cabin_id: int
    trip_id: Optional[int] = None
    ratings: List[RatingCreate] = Field(
        default_factory=list,
        description="List of category ratings"
    )


class ReviewUpdate(BaseModel):
    """Schema for updating a review (all fields optional)"""
    checkin_date: Optional[date] = None
    checkout_date: Optional[date] = None
    season: Optional[str] = Field(None, regex="^(spring|summer|fall|winter)$")
    weather: Optional[str] = None
    companions: Optional[List[str]] = None
    trip_purpose: Optional[List[str]] = None
    overall_rating: Optional[float] = Field(None, ge=1, le=5)
    would_return: Optional[str] = Field(None, regex="^(yes|no|maybe)$")
    would_recommend: Optional[bool] = None
    title: Optional[str] = Field(None, max_length=255)
    summary: Optional[str] = None
    detailed_review: Optional[str] = None
    pros: Optional[List[str]] = None
    cons: Optional[List[str]] = None
    memorable_moments: Optional[str] = None
    things_to_know: Optional[str] = None
    what_to_bring: Optional[str] = None
    best_time_to_visit: Optional[str] = Field(None, max_length=100)
    local_tips: Optional[str] = None
    improvements_needed: Optional[str] = None
    why_return_or_not: Optional[str] = None
    best_season_for_return: Optional[str] = Field(None, regex="^(spring|summer|fall|winter)$")
    what_would_make_us_return: Optional[str] = None
    price_per_night: Optional[float] = Field(None, ge=0)
    cleaning_fee: Optional[float] = Field(None, ge=0)
    other_fees: Optional[float] = Field(None, ge=0)
    total_cost: Optional[float] = Field(None, ge=0)
    nights_stayed: Optional[int] = Field(None, ge=1)


class ReviewResponse(ReviewBase):
    """Schema for review response"""
    id: int
    cabin_id: int
    trip_id: Optional[int] = None
    is_public: bool = False
    featured: bool = False
    created_at: datetime
    updated_at: Optional[datetime] = None
    published_at: Optional[datetime] = None
    ratings: List[RatingResponse] = Field(default_factory=list)

    class Config:
        from_attributes = True


class ReviewListResponse(BaseModel):
    """Lightweight review response for lists"""
    id: int
    cabin_id: int
    cabin_name: Optional[str] = None
    title: Optional[str] = None
    summary: Optional[str] = None
    overall_rating: float
    would_return: str
    checkin_date: date
    checkout_date: date
    season: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True


class ReviewStatsResponse(BaseModel):
    """Review statistics"""
    total_reviews: int
    average_rating: Optional[float] = None
    would_return_yes: int
    would_return_no: int
    would_return_maybe: int
    by_season: dict[str, int] = Field(default_factory=dict)
    category_averages: dict[str, float] = Field(default_factory=dict)
