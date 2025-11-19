"""
Trip service - Business logic for trip operations
"""
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.trip import Trip, TripStatus
from app.models.activity import ActivityLog
from app.models.photo import Photo
from app.schemas.trip import TripCreate, TripUpdate, ActivityLogCreate, ActivityLogUpdate


class TripService:
    """Service for trip operations"""

    @staticmethod
    def create_trip(db: Session, trip_data: TripCreate) -> Trip:
        """Create a new trip"""
        trip_dict = trip_data.model_dump()
        trip = Trip(**trip_dict)
        db.add(trip)
        db.commit()
        db.refresh(trip)
        return trip

    @staticmethod
    def get_trip(db: Session, trip_id: int) -> Optional[Trip]:
        """Get a trip by ID"""
        return db.query(Trip).filter(Trip.id == trip_id).first()

    @staticmethod
    def get_trips(
        db: Session,
        cabin_id: Optional[int] = None,
        status: Optional[TripStatus] = None,
        skip: int = 0,
        limit: int = 20
    ) -> Tuple[List[Trip], int]:
        """Get trips with optional filtering"""
        query = db.query(Trip)

        if cabin_id:
            query = query.filter(Trip.cabin_id == cabin_id)

        if status:
            query = query.filter(Trip.status == status)

        # Get total count
        total_count = query.count()

        # Apply pagination and ordering
        query = query.order_by(
            Trip.planned_checkin.desc().nullslast(),
            Trip.created_at.desc()
        )
        query = query.offset(skip).limit(limit)

        trips = query.all()
        return trips, total_count

    @staticmethod
    def update_trip(
        db: Session,
        trip_id: int,
        trip_data: TripUpdate
    ) -> Optional[Trip]:
        """Update a trip"""
        trip = db.query(Trip).filter(Trip.id == trip_id).first()
        if not trip:
            return None

        # Update fields
        update_data = trip_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(trip, field, value)

        db.commit()
        db.refresh(trip)
        return trip

    @staticmethod
    def delete_trip(db: Session, trip_id: int) -> bool:
        """Delete a trip"""
        trip = db.query(Trip).filter(Trip.id == trip_id).first()
        if not trip:
            return False

        db.delete(trip)
        db.commit()
        return True

    @staticmethod
    def get_trip_stats(db: Session, trip_id: int) -> dict:
        """Get statistics for a trip"""
        trip = db.query(Trip).filter(Trip.id == trip_id).first()
        if not trip:
            return None

        # Get activity count
        activity_count = (
            db.query(func.count(ActivityLog.id))
            .filter(ActivityLog.trip_id == trip_id)
            .scalar()
        )

        # Get photo count
        photo_count = (
            db.query(func.count(Photo.id))
            .filter(Photo.trip_id == trip_id)
            .scalar()
        )

        # Get activity stats
        activities_by_type = {}
        activities = (
            db.query(ActivityLog)
            .filter(ActivityLog.trip_id == trip_id)
            .all()
        )

        for activity in activities:
            activity_type = activity.activity_type.value
            activities_by_type[activity_type] = (
                activities_by_type.get(activity_type, 0) + 1
            )

        return {
            "activity_count": activity_count or 0,
            "photo_count": photo_count or 0,
            "activities_by_type": activities_by_type,
        }

    @staticmethod
    def create_activity(
        db: Session,
        trip_id: int,
        activity_data: ActivityLogCreate
    ) -> ActivityLog:
        """Add an activity to a trip"""
        # Check if trip exists
        trip = db.query(Trip).filter(Trip.id == trip_id).first()
        if not trip:
            raise ValueError("Trip not found")

        activity_dict = activity_data.model_dump()
        activity = ActivityLog(trip_id=trip_id, **activity_dict)
        db.add(activity)
        db.commit()
        db.refresh(activity)
        return activity

    @staticmethod
    def get_trip_activities(
        db: Session,
        trip_id: int,
        activity_type: Optional[str] = None
    ) -> List[ActivityLog]:
        """Get all activities for a trip"""
        query = db.query(ActivityLog).filter(ActivityLog.trip_id == trip_id)

        if activity_type:
            query = query.filter(ActivityLog.activity_type == activity_type)

        query = query.order_by(ActivityLog.date.desc().nullslast(), ActivityLog.id)
        return query.all()

    @staticmethod
    def update_activity(
        db: Session,
        activity_id: int,
        activity_data: ActivityLogUpdate
    ) -> Optional[ActivityLog]:
        """Update an activity"""
        activity = db.query(ActivityLog).filter(ActivityLog.id == activity_id).first()
        if not activity:
            return None

        update_data = activity_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(activity, field, value)

        db.commit()
        db.refresh(activity)
        return activity

    @staticmethod
    def delete_activity(db: Session, activity_id: int) -> bool:
        """Delete an activity"""
        activity = db.query(ActivityLog).filter(ActivityLog.id == activity_id).first()
        if not activity:
            return False

        db.delete(activity)
        db.commit()
        return True

    @staticmethod
    def get_upcoming_trips(db: Session, limit: int = 10) -> List[Trip]:
        """Get upcoming trips (booked or planning)"""
        from datetime import date

        return (
            db.query(Trip)
            .filter(
                Trip.status.in_([TripStatus.BOOKED, TripStatus.PLANNING]),
                Trip.planned_checkin >= date.today()
            )
            .order_by(Trip.planned_checkin)
            .limit(limit)
            .all()
        )

    @staticmethod
    def get_past_trips(db: Session, limit: int = 10) -> List[Trip]:
        """Get past completed trips"""
        return (
            db.query(Trip)
            .filter(Trip.status == TripStatus.COMPLETED)
            .order_by(Trip.actual_checkout.desc().nullslast(), Trip.created_at.desc())
            .limit(limit)
            .all()
        )
