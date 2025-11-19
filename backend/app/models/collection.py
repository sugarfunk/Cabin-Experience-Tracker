"""
Collection model - Organize cabins into custom collections
"""
from sqlalchemy import Column, Integer, String, Table, ForeignKey, Text, DateTime, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func

from app.database import Base

# Association table for many-to-many relationship between Collections and Cabins
cabin_collection = Table(
    "cabin_collection",
    Base.metadata,
    Column("cabin_id", Integer, ForeignKey("cabins.id", ondelete="CASCADE"), primary_key=True),
    Column("collection_id", Integer, ForeignKey("collections.id", ondelete="CASCADE"), primary_key=True),
    Column("added_at", DateTime(timezone=True), server_default=func.now()),
)


class Collection(Base):
    """User-created collections of cabins"""

    __tablename__ = "collections"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)

    # Collection Details
    name = Column(String(255), nullable=False)
    slug = Column(String(255), unique=True, index=True)
    description = Column(Text)

    # Type/Purpose
    collection_type = Column(String(50), default="custom")
    # Types: favorites, want_to_visit, top_10, anniversary_trips, winter_getaways, etc.

    # Display
    icon = Column(String(50), nullable=True)
    color = Column(String(20), nullable=True)
    display_order = Column(Integer, default=0)

    # Status
    is_public = Column(Boolean, default=False)  # For Phase 2

    # Metadata
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

    # Relationships
    cabins = relationship(
        "Cabin",
        secondary=cabin_collection,
        backref="collections",
    )

    def __repr__(self):
        return f"<Collection(name='{self.name}', type='{self.collection_type}')>"
