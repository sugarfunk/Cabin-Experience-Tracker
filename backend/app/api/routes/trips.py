"""
Trip API routes
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.trip import TripStatus
from app.schemas.trip import (
    TripCreate,
    TripUpdate,
    TripResponse,
    TripListResponse,
    ActivityLogCreate,
    ActivityLogUpdate,
    ActivityLogResponse,
)
from app.services.trip_service import TripService
from app.services.cabin_service import CabinService

router = APIRouter()


@router.get("/", response_model=dict)
def get_trips(
    cabin_id: Optional[int] = Query(None, description="Filter by cabin ID"),
    status: Optional[TripStatus] = Query(None, description="Filter by status"),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db)
):
    """Get all trips with optional filtering"""
    trips, total_count = TripService.get_trips(
        db=db,
        cabin_id=cabin_id,
        status=status,
        skip=skip,
        limit=limit
    )

    # Enhance with stats
    trip_list = []
    for trip in trips:
        stats = TripService.get_trip_stats(db, trip.id)
        trip_dict = TripResponse.from_orm(trip).dict()
        trip_dict.update(stats)
        trip_list.append(trip_dict)

    return {
        "trips": trip_list,
        "total": total_count,
        "skip": skip,
        "limit": limit,
    }


@router.post("/", response_model=TripResponse, status_code=201)
def create_trip(
    trip_data: TripCreate,
    db: Session = Depends(get_db)
):
    """Create a new trip"""
    # Verify cabin exists
    cabin = CabinService.get_cabin(db, trip_data.cabin_id)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    try:
        trip = TripService.create_trip(db, trip_data)
        stats = TripService.get_trip_stats(db, trip.id)

        trip_dict = TripResponse.from_orm(trip).dict()
        trip_dict.update(stats)
        return trip_dict
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create trip: {str(e)}"
        )


@router.get("/upcoming", response_model=List[TripResponse])
def get_upcoming_trips(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get upcoming trips (booked or planning)"""
    trips = TripService.get_upcoming_trips(db, limit)

    trip_list = []
    for trip in trips:
        stats = TripService.get_trip_stats(db, trip.id)
        trip_dict = TripResponse.from_orm(trip).dict()
        trip_dict.update(stats)
        trip_list.append(trip_dict)

    return trip_list


@router.get("/past", response_model=List[TripResponse])
def get_past_trips(
    limit: int = Query(10, ge=1, le=50),
    db: Session = Depends(get_db)
):
    """Get past completed trips"""
    trips = TripService.get_past_trips(db, limit)

    trip_list = []
    for trip in trips:
        stats = TripService.get_trip_stats(db, trip.id)
        trip_dict = TripResponse.from_orm(trip).dict()
        trip_dict.update(stats)
        trip_list.append(trip_dict)

    return trip_list


@router.get("/{trip_id}", response_model=TripResponse)
def get_trip(trip_id: int, db: Session = Depends(get_db)):
    """Get a specific trip by ID"""
    trip = TripService.get_trip(db, trip_id)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    stats = TripService.get_trip_stats(db, trip.id)
    trip_dict = TripResponse.from_orm(trip).dict()
    trip_dict.update(stats)
    return trip_dict


@router.put("/{trip_id}", response_model=TripResponse)
def update_trip(
    trip_id: int,
    trip_data: TripUpdate,
    db: Session = Depends(get_db)
):
    """Update a trip"""
    trip = TripService.update_trip(db, trip_id, trip_data)
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")

    stats = TripService.get_trip_stats(db, trip.id)
    trip_dict = TripResponse.from_orm(trip).dict()
    trip_dict.update(stats)
    return trip_dict


@router.delete("/{trip_id}", status_code=204)
def delete_trip(trip_id: int, db: Session = Depends(get_db)):
    """Delete a trip"""
    success = TripService.delete_trip(db, trip_id)
    if not success:
        raise HTTPException(status_code=404, detail="Trip not found")
    return None


# Activity Log endpoints
@router.post("/{trip_id}/activities", response_model=ActivityLogResponse, status_code=201)
def create_activity(
    trip_id: int,
    activity_data: ActivityLogCreate,
    db: Session = Depends(get_db)
):
    """Add an activity to a trip"""
    try:
        activity = TripService.create_activity(db, trip_id, activity_data)
        return activity
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Failed to create activity: {str(e)}"
        )


@router.get("/{trip_id}/activities", response_model=List[ActivityLogResponse])
def get_trip_activities(
    trip_id: int,
    activity_type: Optional[str] = Query(None, description="Filter by activity type"),
    db: Session = Depends(get_db)
):
    """Get all activities for a trip"""
    activities = TripService.get_trip_activities(db, trip_id, activity_type)
    return activities


@router.put("/activities/{activity_id}", response_model=ActivityLogResponse)
def update_activity(
    activity_id: int,
    activity_data: ActivityLogUpdate,
    db: Session = Depends(get_db)
):
    """Update an activity"""
    activity = TripService.update_activity(db, activity_id, activity_data)
    if not activity:
        raise HTTPException(status_code=404, detail="Activity not found")
    return activity


@router.delete("/activities/{activity_id}", status_code=204)
def delete_activity(activity_id: int, db: Session = Depends(get_db)):
    """Delete an activity"""
    success = TripService.delete_activity(db, activity_id)
    if not success:
        raise HTTPException(status_code=404, detail="Activity not found")
    return None
