"""
Photo API routes
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, UploadFile, File, Form, HTTPException, Query
from sqlalchemy.orm import Session
from io import BytesIO

from app.database import get_db
from app.schemas.photo import (
    PhotoResponse,
    PhotoListResponse,
    PhotoUpdate,
    PhotoReorderRequest,
)
from app.services.photo_service import PhotoService
from app.services.cabin_service import CabinService
from app.core.config import settings

router = APIRouter()


@router.post("/upload", response_model=PhotoResponse, status_code=201)
async def upload_photo(
    cabin_id: int = Form(...),
    file: UploadFile = File(...),
    category: Optional[str] = Form("other"),
    caption: Optional[str] = Form(None),
    tags: Optional[str] = Form(None),  # Comma-separated
    trip_id: Optional[int] = Form(None),
    db: Session = Depends(get_db)
):
    """
    Upload a photo for a cabin

    - **cabin_id**: ID of the cabin
    - **file**: Image file (JPEG, PNG)
    - **category**: Photo category (exterior, interior, view, etc.)
    - **caption**: Optional caption
    - **tags**: Optional comma-separated tags
    - **trip_id**: Optional trip ID
    """
    # Verify cabin exists
    cabin = CabinService.get_cabin(db, cabin_id)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    # Validate file type
    if file.content_type not in ["image/jpeg", "image/png", "image/jpg"]:
        raise HTTPException(
            status_code=400,
            detail="Invalid file type. Only JPEG and PNG are supported."
        )

    # Check file size
    contents = await file.read()
    file_size_mb = len(contents) / (1024 * 1024)
    if file_size_mb > settings.MAX_IMAGE_SIZE_MB:
        raise HTTPException(
            status_code=400,
            detail=f"File too large. Maximum size is {settings.MAX_IMAGE_SIZE_MB}MB"
        )

    # Parse tags
    tag_list = [t.strip() for t in tags.split(",")] if tags else []

    # Create photo
    try:
        image_data = BytesIO(contents)
        photo = PhotoService.create_photo(
            db=db,
            cabin_id=cabin_id,
            image_data=image_data,
            filename=file.filename,
            category=category,
            tags=tag_list,
            caption=caption,
            trip_id=trip_id,
        )
        return photo
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to upload photo: {str(e)}")


@router.get("/cabin/{cabin_id}", response_model=List[PhotoListResponse])
def get_cabin_photos(
    cabin_id: int,
    category: Optional[str] = Query(None, description="Filter by category"),
    skip: int = Query(0, ge=0),
    limit: int = Query(100, ge=1, le=500),
    db: Session = Depends(get_db)
):
    """
    Get all photos for a cabin
    """
    photos = PhotoService.get_cabin_photos(
        db=db,
        cabin_id=cabin_id,
        category=category,
        skip=skip,
        limit=limit,
    )
    return photos


@router.get("/{photo_id}", response_model=PhotoResponse)
def get_photo(photo_id: int, db: Session = Depends(get_db)):
    """Get a specific photo by ID"""
    photo = PhotoService.get_photo(db, photo_id)
    if not photo:
        raise HTTPException(status_code=404, detail="Photo not found")
    return photo


@router.put("/{photo_id}", response_model=PhotoResponse)
def update_photo(
    photo_id: int,
    photo_update: PhotoUpdate,
    db: Session = Depends(get_db)
):
    """Update photo metadata"""
    photo = PhotoService.update_photo(
        db=db,
        photo_id=photo_id,
        category=photo_update.category,
        tags=photo_update.tags,
        caption=photo_update.caption,
        description=photo_update.description,
        display_order=photo_update.display_order,
        is_featured=photo_update.is_featured,
        is_cover=photo_update.is_cover,
    )
    if not photo:
        raise HTTPException(status_code=404, detail="Photo not found")
    return photo


@router.delete("/{photo_id}", status_code=204)
def delete_photo(photo_id: int, db: Session = Depends(get_db)):
    """Delete a photo"""
    success = PhotoService.delete_photo(db, photo_id)
    if not success:
        raise HTTPException(status_code=404, detail="Photo not found")
    return None


@router.get("/cabin/{cabin_id}/cover", response_model=Optional[PhotoResponse])
def get_cover_photo(cabin_id: int, db: Session = Depends(get_db)):
    """Get the cover photo for a cabin"""
    photo = PhotoService.get_cover_photo(db, cabin_id)
    if not photo:
        return None
    return photo


@router.get("/cabin/{cabin_id}/featured", response_model=List[PhotoResponse])
def get_featured_photos(cabin_id: int, db: Session = Depends(get_db)):
    """Get featured photos for a cabin"""
    photos = PhotoService.get_featured_photos(db, cabin_id)
    return photos


@router.post("/reorder", status_code=200)
def reorder_photos(
    reorder_request: PhotoReorderRequest,
    db: Session = Depends(get_db)
):
    """
    Reorder photos

    Pass a dict of photo_id to display_order
    Example: {"1": 0, "2": 1, "3": 2}
    """
    success = PhotoService.reorder_photos(db, reorder_request.photo_orders)
    if not success:
        raise HTTPException(status_code=500, detail="Failed to reorder photos")
    return {"message": "Photos reordered successfully"}
