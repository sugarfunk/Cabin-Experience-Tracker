"""
Pydantic schemas for Cabin model
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field, validator
from slugify import slugify


# Base schema with common attributes
class CabinBase(BaseModel):
    """Base cabin schema"""
    name: str = Field(..., min_length=1, max_length=255)
    nickname: Optional[str] = Field(None, max_length=255)
    state: Optional[str] = Field(None, max_length=100)
    region: Optional[str] = Field(None, max_length=100)
    town: Optional[str] = Field(None, max_length=100)
    nearest_town: Optional[str] = Field(None, max_length=100)
    distance_to_town: Optional[float] = None
    mountain_range: Optional[str] = Field(None, max_length=100)
    zone: Optional[str] = Field(None, max_length=100)
    elevation: Optional[int] = None

    # Coordinates as lat, lon
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)

    distance_from_home: Optional[float] = None
    driving_time_from_home: Optional[int] = None

    booking_platform: Optional[str] = Field(None, max_length=100)
    listing_url: Optional[str] = None
    external_id: Optional[str] = Field(None, max_length=100)

    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[float] = Field(None, ge=0)
    max_occupancy: Optional[int] = Field(None, ge=1)
    square_feet: Optional[int] = Field(None, ge=0)

    pet_friendly: bool = False
    accessibility_features: List[str] = Field(default_factory=list)
    amenities: List[str] = Field(default_factory=list)

    price_per_night_min: Optional[float] = Field(None, ge=0)
    price_per_night_max: Optional[float] = Field(None, ge=0)
    typical_cleaning_fee: Optional[float] = Field(None, ge=0)

    description: Optional[str] = None
    owner_notes: Optional[str] = None

    active: bool = True
    bookmarked: bool = False
    wishlist: bool = False


# Schema for creating a cabin
class CabinCreate(CabinBase):
    """Schema for creating a cabin"""
    pass


# Schema for updating a cabin
class CabinUpdate(BaseModel):
    """Schema for updating a cabin (all fields optional)"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    nickname: Optional[str] = Field(None, max_length=255)
    state: Optional[str] = Field(None, max_length=100)
    region: Optional[str] = Field(None, max_length=100)
    town: Optional[str] = Field(None, max_length=100)
    nearest_town: Optional[str] = Field(None, max_length=100)
    distance_to_town: Optional[float] = None
    mountain_range: Optional[str] = Field(None, max_length=100)
    zone: Optional[str] = Field(None, max_length=100)
    elevation: Optional[int] = None
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)
    distance_from_home: Optional[float] = None
    driving_time_from_home: Optional[int] = None
    booking_platform: Optional[str] = Field(None, max_length=100)
    listing_url: Optional[str] = None
    external_id: Optional[str] = Field(None, max_length=100)
    bedrooms: Optional[int] = Field(None, ge=0)
    bathrooms: Optional[float] = Field(None, ge=0)
    max_occupancy: Optional[int] = Field(None, ge=1)
    square_feet: Optional[int] = Field(None, ge=0)
    pet_friendly: Optional[bool] = None
    accessibility_features: Optional[List[str]] = None
    amenities: Optional[List[str]] = None
    price_per_night_min: Optional[float] = Field(None, ge=0)
    price_per_night_max: Optional[float] = Field(None, ge=0)
    typical_cleaning_fee: Optional[float] = Field(None, ge=0)
    description: Optional[str] = None
    owner_notes: Optional[str] = None
    active: Optional[bool] = None
    bookmarked: Optional[bool] = None
    wishlist: Optional[bool] = None


# Schema for cabin response
class CabinResponse(CabinBase):
    """Schema for cabin response"""
    id: int
    slug: str
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    created_at: datetime
    updated_at: Optional[datetime] = None

    # Computed fields
    photo_count: int = 0
    review_count: int = 0
    average_rating: Optional[float] = None

    class Config:
        from_attributes = True


# Schema for cabin list response (lighter)
class CabinListResponse(BaseModel):
    """Schema for cabin list response (lighter version)"""
    id: int
    name: str
    nickname: Optional[str] = None
    slug: str
    zone: Optional[str] = None
    state: Optional[str] = None
    region: Optional[str] = None
    bedrooms: Optional[int] = None
    bathrooms: Optional[float] = None
    pet_friendly: bool = False
    bookmarked: bool = False
    wishlist: bool = False
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    distance_from_home: Optional[float] = None
    photo_count: int = 0
    review_count: int = 0
    average_rating: Optional[float] = None
    cover_photo_url: Optional[str] = None

    class Config:
        from_attributes = True


# Schema for cabin search/filter
class CabinFilter(BaseModel):
    """Schema for filtering cabins"""
    search: Optional[str] = None
    zone: Optional[str] = None
    state: Optional[str] = None
    region: Optional[str] = None
    min_bedrooms: Optional[int] = None
    max_bedrooms: Optional[int] = None
    min_bathrooms: Optional[float] = None
    pet_friendly: Optional[bool] = None
    amenities: Optional[List[str]] = None
    min_rating: Optional[float] = Field(None, ge=1, le=5)
    max_distance: Optional[float] = None  # miles from home
    min_price: Optional[float] = None
    max_price: Optional[float] = None
    bookmarked: Optional[bool] = None
    wishlist: Optional[bool] = None

    # Pagination
    skip: int = Field(0, ge=0)
    limit: int = Field(20, ge=1, le=100)

    # Sorting
    sort_by: Optional[str] = Field("created_at", regex="^(created_at|name|rating|distance|price)$")
    sort_order: Optional[str] = Field("desc", regex="^(asc|desc)$")
