"""
Trip model - Trip planning and tracking
"""
from sqlalchemy import Column, Integer, String, Date, Float, ForeignKey, Text, JSON, DateTime, Enum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum

from app.database import Base


class TripStatus(str, enum.Enum):
    """Trip status enum"""
    WISHLIST = "wishlist"
    RESEARCHING = "researching"
    PLANNING = "planning"
    BOOKED = "booked"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class Trip(Base):
    """Trip planning and tracking"""

    __tablename__ = "trips"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Key
    cabin_id = Column(Integer, ForeignKey("cabins.id", ondelete="CASCADE"), nullable=False, index=True)

    # Trip Details
    name = Column(String(255))  # "Anniversary Weekend", "Fall Colors Trip"
    planned_checkin = Column(Date, nullable=True)
    planned_checkout = Column(Date, nullable=True)
    actual_checkin = Column(Date, nullable=True)
    actual_checkout = Column(Date, nullable=True)

    # Status
    status = Column(Enum(TripStatus), default=TripStatus.WISHLIST, index=True)

    # Budget
    estimated_cost = Column(Float, nullable=True)
    actual_cost = Column(Float, nullable=True)
    budget_notes = Column(Text)

    # Planning
    itinerary = Column(JSON, nullable=True)
    # Example: [{"day": 1, "activities": ["Check in", "Hike to waterfall", "Hot tub"]}, ...]

    packing_list = Column(JSON, nullable=True)
    # Example: {"packed": ["hiking boots", "coffee"], "needed": ["firewood"]}

    notes = Column(Text)

    # Booking Details
    booking_confirmation = Column(String(100))
    booking_platform = Column(String(100))
    booking_url = Column(Text)

    # Companions
    companions = Column(JSON, nullable=True)
    # Example: [{"name": "Partner", "type": "adult"}, {"name": "Dog", "type": "pet"}]

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    cabin = relationship("Cabin", back_populates="trips")
    activities = relationship("ActivityLog", back_populates="trip", cascade="all, delete-orphan")
    photos = relationship("Photo", back_populates="trip")
    review = relationship("Review", back_populates="trip", uselist=False)

    def __repr__(self):
        return f"<Trip(name='{self.name}', status='{self.status}')>"
