"""
Pydantic schemas for Photo model
"""
from typing import Optional, List
from datetime import datetime
from pydantic import BaseModel, Field


class PhotoBase(BaseModel):
    """Base photo schema"""
    category: Optional[str] = Field("other", max_length=50)
    tags: List[str] = Field(default_factory=list)
    caption: Optional[str] = None
    description: Optional[str] = None
    display_order: int = Field(0, ge=0)
    is_featured: bool = False
    is_cover: bool = False


class PhotoCreate(PhotoBase):
    """Schema for creating a photo (metadata only, file uploaded separately)"""
    cabin_id: int
    trip_id: Optional[int] = None


class PhotoUpdate(BaseModel):
    """Schema for updating a photo"""
    category: Optional[str] = Field(None, max_length=50)
    tags: Optional[List[str]] = None
    caption: Optional[str] = None
    description: Optional[str] = None
    display_order: Optional[int] = Field(None, ge=0)
    is_featured: Optional[bool] = None
    is_cover: Optional[bool] = None


class PhotoResponse(PhotoBase):
    """Schema for photo response"""
    id: int
    cabin_id: int
    trip_id: Optional[int] = None
    original_filename: str
    url_original: str
    url_large: str
    url_medium: str
    url_thumbnail: str
    file_size: int
    width: int
    height: int
    format: str
    exif_data: Optional[dict] = None
    taken_at: Optional[datetime] = None
    uploaded_at: datetime
    processed_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PhotoListResponse(BaseModel):
    """Lightweight photo response for lists"""
    id: int
    cabin_id: int
    url_thumbnail: str
    url_medium: str
    category: str
    caption: Optional[str] = None
    is_cover: bool = False
    is_featured: bool = False
    display_order: int

    class Config:
        from_attributes = True


class PhotoReorderRequest(BaseModel):
    """Schema for reordering photos"""
    photo_orders: dict[int, int] = Field(
        ...,
        description="Dict of photo_id to display_order"
    )
