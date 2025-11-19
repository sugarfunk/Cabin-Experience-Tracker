"""
Photo model - Image management for cabins
"""
from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text, ARRAY, JSON
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base


class Photo(Base):
    """Photo model for cabin images"""

    __tablename__ = "photos"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Foreign Keys
    cabin_id = Column(Integer, ForeignKey("cabins.id", ondelete="CASCADE"), nullable=False, index=True)
    trip_id = Column(Integer, ForeignKey("trips.id", ondelete="SET NULL"), nullable=True, index=True)

    # Image Storage
    original_filename = Column(String(255))
    storage_key = Column(String(500), unique=True, nullable=False)  # MinIO object key

    # Image URLs (generated from storage_key)
    # These are stored for convenience but can be regenerated
    url_original = Column(Text)
    url_large = Column(Text)
    url_medium = Column(Text)
    url_thumbnail = Column(Text)

    # Image Metadata
    file_size = Column(Integer)  # bytes
    width = Column(Integer)
    height = Column(Integer)
    format = Column(String(10))  # JPEG, PNG, etc.

    # EXIF Data
    exif_data = Column(JSON, nullable=True)
    taken_at = Column(DateTime(timezone=True), nullable=True)  # From EXIF if available

    # Organization
    category = Column(String(50), index=True)
    # Categories: exterior, interior, view, kitchen, bedroom, bathroom,
    #             deck, hot_tub, fire_pit, amenity, nearby_trail, town, other

    tags = Column(ARRAY(String), default=[])
    # Tags: mountain_view, sunset, sunrise, wildlife, winter, summer, etc.

    caption = Column(Text, nullable=True)
    description = Column(Text, nullable=True)

    # Display
    display_order = Column(Integer, default=0)
    is_featured = Column(Boolean, default=False)
    is_cover = Column(Boolean, default=False)

    # Source
    source = Column(String(50), default="upload")
    # Sources: upload, listing, import, etc.
    listing_photo = Column(Boolean, default=False)  # Is this from original listing?

    # Metadata
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    processed_at = Column(DateTime(timezone=True), nullable=True)

    # Relationships
    cabin = relationship("Cabin", back_populates="photos")
    trip = relationship("Trip", back_populates="photos")

    def __repr__(self):
        return f"<Photo(cabin_id={self.cabin_id}, category='{self.category}')>"
