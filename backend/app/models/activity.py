"""
Activity Log model - Track activities during trips
"""
from sqlalchemy import Column, Integer, String, Float, Date, ForeignKey, Text, Enum, JSON, Boolean
from sqlalchemy.orm import relationship
import enum

from app.database import Base


class ActivityType(str, enum.Enum):
    """Types of activities during cabin trips"""
    HIKE = "hike"
    RUN = "run"
    RESTAURANT = "restaurant"
    TOWN_VISIT = "town_visit"
    WATERFALL = "waterfall"
    SCENIC_DRIVE = "scenic_drive"
    WILDLIFE = "wildlife"
    FISHING = "fishing"
    BIKING = "biking"
    SHOPPING = "shopping"
    BREWERY = "brewery"
    WINERY = "winery"
    ATTRACTION = "attraction"
    OTHER = "other"


class ActivityLog(Base):
    """Log of activities during a trip"""

    __tablename__ = "activity_logs"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    trip_id = Column(Integer, ForeignKey("trips.id", ondelete="CASCADE"), nullable=False, index=True)

    # Activity Details
    activity_type = Column(Enum(ActivityType), nullable=False)
    name = Column(String(255), nullable=False)
    date = Column(Date, nullable=True)

    # Rating
    rating = Column(Float, nullable=True)  # 1-5

    # Location
    location = Column(String(255))
    address = Column(Text)

    # Stats (for hikes/runs)
    distance = Column(Float, nullable=True)  # miles
    elevation_gain = Column(Integer, nullable=True)  # feet
    duration = Column(Integer, nullable=True)  # minutes
    difficulty = Column(String(20), nullable=True)  # easy, moderate, hard, strenuous

    # Details
    notes = Column(Text)
    would_recommend = Column(Boolean, default=True)
    would_repeat = Column(Boolean, default=True)

    # Links
    external_url = Column(Text)  # AllTrails, Google Maps, etc.

    # Additional data
    metadata = Column(JSON, nullable=True)
    # Can store trail conditions, menu items, wait times, etc.

    # Relationships
    trip = relationship("Trip", back_populates="activities")

    def __repr__(self):
        return f"<ActivityLog(type='{self.activity_type}', name='{self.name}')>"
