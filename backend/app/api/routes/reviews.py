"""
Review API routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()


@router.get("/")
def get_reviews(db: Session = Depends(get_db)):
    """Get all reviews"""
    return {"message": "Reviews endpoint - coming soon"}


@router.post("/")
def create_review(db: Session = Depends(get_db)):
    """Create a new review"""
    return {"message": "Create review endpoint - coming soon"}


@router.get("/{review_id}")
def get_review(review_id: int, db: Session = Depends(get_db)):
    """Get a specific review"""
    return {"message": f"Review {review_id} - coming soon"}
