"""
Rating models - Comprehensive rating system for cabin reviews
"""
from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, Enum
from sqlalchemy.orm import relationship
import enum

from app.database import Base


class RatingCategory(str, enum.Enum):
    """Rating categories for comprehensive cabin evaluation"""

    # Overall
    OVERALL_SATISFACTION = "overall_satisfaction"

    # The Cabin Itself
    CLEANLINESS = "cleanliness"
    COMFORT = "comfort"
    DECOR = "decor"
    KITCHEN_QUALITY = "kitchen_quality"
    BATHROOM_QUALITY = "bathroom_quality"
    TEMPERATURE_CONTROL = "temperature_control"
    LIGHTING = "lighting"
    STORAGE_SPACE = "storage_space"
    WIFI_QUALITY = "wifi_quality"
    CELL_SERVICE = "cell_service"
    TV_ENTERTAINMENT = "tv_entertainment"
    BED_COMFORT = "bed_comfort"

    # Outdoor Space & Amenities
    DECK_PATIO_QUALITY = "deck_patio_quality"
    HOT_TUB = "hot_tub"
    FIRE_PIT = "fire_pit"
    GRILL_QUALITY = "grill_quality"
    OUTDOOR_SEATING = "outdoor_seating"
    PRIVACY = "privacy"
    PARKING_CONVENIENCE = "parking_convenience"

    # Views & Setting
    MOUNTAIN_VIEWS = "mountain_views"
    NATURE_IMMERSION = "nature_immersion"
    SUNRISE_SUNSET = "sunrise_sunset"
    NIGHT_SKY = "night_sky"
    WILDLIFE_SIGHTINGS = "wildlife_sightings"
    NOISE_LEVEL = "noise_level"
    SEASONAL_BEAUTY = "seasonal_beauty"

    # Nearby Activities
    HIKING_ACCESS = "hiking_access"
    HIKING_QUALITY = "hiking_quality"
    RUNNING_ROUTES = "running_routes"
    TOWN_PROXIMITY = "town_proximity"
    WATERFALLS_NEARBY = "waterfalls_nearby"
    SCENIC_DRIVES = "scenic_drives"
    OTHER_ACTIVITIES = "other_activities"

    # Value & Logistics
    VALUE_FOR_MONEY = "value_for_money"
    CHECKIN_CHECKOUT = "checkin_checkout"
    HOST_RESPONSIVENESS = "host_responsiveness"
    LISTING_ACCURACY = "listing_accuracy"
    NO_HIDDEN_FEES = "no_hidden_fees"
    PET_ACCOMMODATION = "pet_accommodation"

    # Anxiety-Friendly Features
    SENSE_OF_SECURITY = "sense_of_security"
    ISOLATION_LEVEL = "isolation_level"
    EASY_NAVIGATION = "easy_navigation"
    CLEAR_INSTRUCTIONS = "clear_instructions"
    EMERGENCY_ACCESS = "emergency_access"


class Rating(Base):
    """Individual rating for a specific category"""

    __tablename__ = "ratings"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    review_id = Column(Integer, ForeignKey("reviews.id", ondelete="CASCADE"), nullable=False, index=True)

    # Rating Details
    category = Column(Enum(RatingCategory), nullable=False, index=True)
    score = Column(Float, nullable=False)  # 1-5 scale, allows 0.5 increments
    notes = Column(Text, nullable=True)

    # Relationships
    review = relationship("Review", back_populates="ratings")

    def __repr__(self):
        return f"<Rating(category='{self.category}', score={self.score})>"
