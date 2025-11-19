"""
Photo API routes
"""
from fastapi import APIRouter, Depends, UploadFile, File
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()


@router.post("/upload")
async def upload_photo(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Upload a photo"""
    return {"message": "Photo upload endpoint - coming soon"}


@router.get("/{photo_id}")
def get_photo(photo_id: int, db: Session = Depends(get_db)):
    """Get a specific photo"""
    return {"message": f"Photo {photo_id} - coming soon"}


@router.delete("/{photo_id}")
def delete_photo(photo_id: int, db: Session = Depends(get_db)):
    """Delete a photo"""
    return {"message": f"Delete photo {photo_id} - coming soon"}
