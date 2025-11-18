"""
Analytics API routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()


@router.get("/stats")
def get_personal_stats(db: Session = Depends(get_db)):
    """Get personal statistics"""
    return {"message": "Personal stats endpoint - coming soon"}


@router.get("/insights")
def get_cabin_insights(db: Session = Depends(get_db)):
    """Get cabin insights"""
    return {"message": "Cabin insights endpoint - coming soon"}


@router.get("/trends")
def get_trends(db: Session = Depends(get_db)):
    """Get trend analysis"""
    return {"message": "Trends endpoint - coming soon"}
