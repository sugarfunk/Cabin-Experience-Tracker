"""
Review model - Detailed cabin stay reviews
"""
from sqlalchemy import Column, Integer, String, Boolean, Date, ForeignKey, Text, ARRAY, JSON, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Review(Base):
    """Comprehensive review of a cabin stay"""

    __tablename__ = "reviews"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Keys
    cabin_id = Column(Integer, ForeignKey("cabins.id", ondelete="CASCADE"), nullable=False, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id", ondelete="SET NULL"), nullable=True, index=True)

    # Visit Details
    checkin_date = Column(Date, nullable=False)
    checkout_date = Column(Date, nullable=False)
    season = Column(String(20))  # spring, summer, fall, winter
    weather = Column(String(100))  # "Sunny and warm", "Rainy and cool", etc.

    # Who came
    companions = Column(ARRAY(String), default=[])
    # Example: ["partner", "family", "friends", "solo"]

    # Purpose of trip
    trip_purpose = Column(ARRAY(String), default=[])
    # Example: ["relaxation", "hiking", "celebration", "work_retreat"]

    # Overall Rating
    overall_rating = Column(Float, nullable=False)  # 1-5
    would_return = Column(String(10))  # "yes", "no", "maybe"
    would_recommend = Column(Boolean, default=True)

    # Written Content
    title = Column(String(255))
    summary = Column(Text)
    detailed_review = Column(Text)

    # Structured Content
    pros = Column(ARRAY(String), default=[])
    cons = Column(ARRAY(String), default=[])
    memorable_moments = Column(Text)
    things_to_know = Column(Text)
    what_to_bring = Column(Text)
    best_time_to_visit = Column(String(100))
    local_tips = Column(Text)
    improvements_needed = Column(Text)

    # Return Notes
    why_return_or_not = Column(Text)
    best_season_for_return = Column(String(20))
    what_would_make_us_return = Column(Text)

    # Pricing (Historical record)
    price_per_night = Column(Float)
    cleaning_fee = Column(Float)
    other_fees = Column(Float, default=0)
    total_cost = Column(Float)
    nights_stayed = Column(Integer)

    # Status
    is_public = Column(Boolean, default=False)  # For Phase 2
    featured = Column(Boolean, default=False)

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    published_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    cabin = relationship("Cabin", back_populates="reviews")
    trip = relationship("Trip", back_populates="review")
    ratings = relationship("Rating", back_populates="review", cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Review(cabin_id={self.cabin_id}, rating={self.overall_rating})>"
