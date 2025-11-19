"""
Analytics API routes
"""
from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.services.analytics_service import AnalyticsService

router = APIRouter()


@router.get("/stats")
def get_personal_stats(db: Session = Depends(get_db)):
    """
    Get personal statistics

    Returns:
    - Total cabins tracked
    - Total trips completed
    - Total nights in cabins
    - Total spent
    - Average rating given
    - Most visited zones
    - Favorite season
    """
    return AnalyticsService.get_personal_stats(db)


@router.get("/insights")
def get_cabin_insights(db: Session = Depends(get_db)):
    """
    Get cabin insights

    Returns:
    - Best overall cabins (by rating)
    - Best value cabins (rating vs price)
    - Most photographed cabins
    - Most reviewed cabins
    """
    return AnalyticsService.get_cabin_insights(db)


@router.get("/trends")
def get_trends(
    months: int = Query(12, ge=1, le=60, description="Number of months to analyze"),
    db: Session = Depends(get_db)
):
    """
    Get trend analysis

    Returns trends over the specified number of months:
    - Trips by month
    - Spending by month
    - Ratings by month
    """
    return AnalyticsService.get_trends(db, months)


@router.get("/activities")
def get_activity_stats(db: Session = Depends(get_db)):
    """
    Get activity statistics

    Returns:
    - Total activities logged
    - Activities by type
    - Total hiking/running miles
    - Top rated activities
    """
    return AnalyticsService.get_activity_stats(db)
