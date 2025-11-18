"""
Trip API routes
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db

router = APIRouter()


@router.get("/")
def get_trips(db: Session = Depends(get_db)):
    """Get all trips"""
    return {"message": "Trips endpoint - coming soon"}


@router.post("/")
def create_trip(db: Session = Depends(get_db)):
    """Create a new trip"""
    return {"message": "Create trip endpoint - coming soon"}


@router.get("/{trip_id}")
def get_trip(trip_id: int, db: Session = Depends(get_db)):
    """Get a specific trip"""
    return {"message": f"Trip {trip_id} - coming soon"}
