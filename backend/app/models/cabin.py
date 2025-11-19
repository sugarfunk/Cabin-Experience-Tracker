"""
Cabin model - Core entity representing a mountain cabin
"""
from sqlalchemy import Column, Integer, String, Float, Boolean, Text, ARRAY, JSON, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from geoalchemy2 import Geography

from app.database import Base


class Cabin(Base):
    """Mountain cabin model with comprehensive details"""

    __tablename__ = "cabins"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Basic Information
    name = Column(String(255), nullable=False, index=True)
    nickname = Column(String(255), nullable=True)
    slug = Column(String(255), unique=True, index=True)

    # Location Information
    state = Column(String(100), index=True)
    region = Column(String(100), index=True)  # e.g., "Blue Ridge", "Smokies"
    town = Column(String(100))
    nearest_town = Column(String(100))
    distance_to_town = Column(Float)  # in miles
    mountain_range = Column(String(100))
    zone = Column(String(100), index=True)  # e.g., "Chattahoochee", "Smokies"
    elevation = Column(Integer)  # feet above sea level

    # Geographic coordinates (PostGIS)
    coordinates = Column(Geography(geometry_type="POINT", srid=4326))

    # Driving distances
    distance_from_home = Column(Float)  # miles
    driving_time_from_home = Column(Integer)  # minutes

    # Booking Information
    booking_platform = Column(String(100))  # "Airbnb", "VRBO", "Direct", etc.
    listing_url = Column(Text)
    external_id = Column(String(100))  # Platform-specific ID

    # Size & Capacity
    bedrooms = Column(Integer)
    bathrooms = Column(Float)  # Can be 2.5, etc.
    max_occupancy = Column(Integer)
    square_feet = Column(Integer, nullable=True)

    # Features
    pet_friendly = Column(Boolean, default=False)
    accessibility_features = Column(ARRAY(String), default=[])

    # Amenities (stored as array for flexibility)
    amenities = Column(ARRAY(String), default=[])
    # Example: ["hot_tub", "fire_pit", "grill", "wifi", "fireplace", "game_room"]

    # Pricing (Note: stored per review/trip for historical accuracy)
    # These are just estimates/ranges
    price_per_night_min = Column(Float, nullable=True)
    price_per_night_max = Column(Float, nullable=True)
    typical_cleaning_fee = Column(Float, nullable=True)

    # Additional Details
    description = Column(Text)
    owner_notes = Column(Text)  # Personal notes about owner/property manager

    # Status
    active = Column(Boolean, default=True)
    bookmarked = Column(Boolean, default=False)
    wishlist = Column(Boolean, default=False)

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    photos = relationship("Photo", back_populates="cabin", cascade="all, delete-orphan")
    reviews = relationship("Review", back_populates="cabin", cascade="all, delete-orphan")
    trips = relationship("Trip", back_populates="cabin", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Cabin(name='{self.name}', zone='{self.zone}')>"
