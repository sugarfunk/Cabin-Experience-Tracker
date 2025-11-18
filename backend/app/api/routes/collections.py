"""
Collection API routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()


@router.get("/")
def get_collections(db: Session = Depends(get_db)):
    """Get all collections"""
    return {"message": "Collections endpoint - coming soon"}


@router.post("/")
def create_collection(db: Session = Depends(get_db)):
    """Create a new collection"""
    return {"message": "Create collection endpoint - coming soon"}


@router.post("/{collection_id}/cabins")
def add_cabin_to_collection(collection_id: int, db: Session = Depends(get_db)):
    """Add a cabin to a collection"""
    return {"message": f"Add cabin to collection {collection_id} - coming soon"}
