"""
Review API routes
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.review import (
    ReviewCreate,
    ReviewUpdate,
    ReviewResponse,
    ReviewListResponse,
    ReviewStatsResponse,
    RatingCreate,
    RatingResponse,
)
from app.services.review_service import ReviewService
from app.services.cabin_service import CabinService

router = APIRouter()


@router.get("/", response_model=dict)
def get_reviews(
    cabin_id: Optional[int] = Query(None, description="Filter by cabin ID"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all reviews with optional filtering"""
    reviews, total_count = ReviewService.get_reviews(
        db=db,
        cabin_id=cabin_id,
        skip=skip,
        limit=limit
    )

    return {
        "reviews": [ReviewResponse.from_orm(r) for r in reviews],
        "total": total_count,
        "skip": skip,
        "limit": limit,
    }


@router.post("/", response_model=ReviewResponse, status_code=201)
def create_review(
    review_data: ReviewCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new review with ratings

    This endpoint allows you to create a comprehensive cabin review
    including ratings across multiple categories.
    """
    # Verify cabin exists
    cabin = CabinService.get_cabin(db, review_data.cabin_id)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    try:
        review = ReviewService.create_review(db, review_data)
        return review
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create review: {str(e)}"
        )


@router.get("/{review_id}", response_model=ReviewResponse)
def get_review(review_id: int, db: Session = Depends(get_db)):
    """Get a specific review by ID"""
    review = ReviewService.get_review(db, review_id)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.put("/{review_id}", response_model=ReviewResponse)
def update_review(
    review_id: int,
    review_data: ReviewUpdate,
    db: Session = Depends(get_db)
):
    """Update a review"""
    review = ReviewService.update_review(db, review_id, review_data)
    if not review:
        raise HTTPException(status_code=404, detail="Review not found")
    return review


@router.delete("/{review_id}", status_code=204)
def delete_review(review_id: int, db: Session = Depends(get_db)):
    """Delete a review"""
    success = ReviewService.delete_review(db, review_id)
    if not success:
        raise HTTPException(status_code=404, detail="Review not found")
    return None


@router.post("/{review_id}/ratings", response_model=RatingResponse, status_code=201)
def add_rating(
    review_id: int,
    rating_data: RatingCreate,
    db: Session = Depends(get_db)
):
    """Add a rating to a review"""
    try:
        rating = ReviewService.add_rating(db, review_id, rating_data)
        return rating
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to add rating: {str(e)}")


@router.get("/cabin/{cabin_id}/stats", response_model=ReviewStatsResponse)
def get_cabin_review_stats(cabin_id: int, db: Session = Depends(get_db)):
    """Get review statistics for a cabin"""
    # Verify cabin exists
    cabin = CabinService.get_cabin(db, cabin_id)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    stats = ReviewService.get_cabin_review_stats(db, cabin_id)
    return stats


@router.get("/rating-categories", response_model=List[dict])
def get_rating_categories():
    """
    Get all available rating categories with descriptions

    Returns a list of all 40+ rating categories that can be used
    when creating reviews.
    """
    return ReviewService.get_all_rating_categories()
