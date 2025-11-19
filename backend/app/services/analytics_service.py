"""
Analytics service - Business logic for analytics and insights
"""
from typing import List, Dict
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import datetime, timedelta

from app.models.cabin import Cabin
from app.models.review import Review
from app.models.trip import Trip, TripStatus
from app.models.photo import Photo
from app.models.activity import ActivityLog


class AnalyticsService:
    """Service for analytics and insights"""

    @staticmethod
    def get_personal_stats(db: Session) -> dict:
        """Get personal statistics"""
        # Total cabins
        total_cabins = db.query(func.count(Cabin.id)).scalar()

        # Total trips
        total_trips = db.query(func.count(Trip.id)).filter(
            Trip.status == TripStatus.COMPLETED
        ).scalar()

        # Total nights
        total_nights = db.query(
            func.sum(
                func.julianday(Trip.actual_checkout) - func.julianday(Trip.actual_checkin)
            )
        ).filter(Trip.status == TripStatus.COMPLETED).scalar()

        # Total spent
        total_spent = db.query(
            func.sum(Trip.actual_cost)
        ).filter(Trip.status == TripStatus.COMPLETED).scalar()

        # Average rating
        avg_rating = db.query(func.avg(Review.overall_rating)).scalar()

        # Most visited zones
        zone_counts = db.query(
            Cabin.zone,
            func.count(Trip.id).label("visit_count")
        ).join(Trip).filter(
            Trip.status == TripStatus.COMPLETED
        ).group_by(Cabin.zone).order_by(func.count(Trip.id).desc()).limit(5).all()

        # Favorite season
        season_counts = db.query(
            Review.season,
            func.count(Review.id)
        ).group_by(Review.season).order_by(func.count(Review.id).desc()).all()

        return {
            "total_cabins": total_cabins or 0,
            "total_trips": total_trips or 0,
            "total_nights": int(total_nights or 0),
            "total_spent": float(total_spent or 0),
            "average_rating": round(float(avg_rating or 0), 2),
            "most_visited_zones": [
                {"zone": z[0], "count": z[1]} for z in zone_counts if z[0]
            ],
            "favorite_season": season_counts[0][0] if season_counts else None,
            "by_season": {s[0]: s[1] for s in season_counts if s[0]},
        }

    @staticmethod
    def get_cabin_insights(db: Session) -> dict:
        """Get cabin insights"""
        # Best overall cabins (by rating)
        best_cabins = db.query(
            Cabin.id,
            Cabin.name,
            func.avg(Review.overall_rating).label("avg_rating")
        ).join(Review).group_by(Cabin.id).order_by(
            func.avg(Review.overall_rating).desc()
        ).limit(10).all()

        # Best value cabins (rating vs price)
        value_cabins = db.query(
            Cabin.id,
            Cabin.name,
            func.avg(Review.overall_rating).label("avg_rating"),
            func.avg(Review.price_per_night).label("avg_price")
        ).join(Review).group_by(Cabin.id).all()

        # Calculate value score (rating / (price / 100))
        value_scores = []
        for cabin in value_cabins:
            if cabin.avg_price and cabin.avg_price > 0:
                value_score = cabin.avg_rating / (cabin.avg_price / 100)
                value_scores.append({
                    "cabin_id": cabin.id,
                    "cabin_name": cabin.name,
                    "avg_rating": round(cabin.avg_rating, 2),
                    "avg_price": round(cabin.avg_price, 2),
                    "value_score": round(value_score, 2),
                })

        value_scores.sort(key=lambda x: x["value_score"], reverse=True)

        # Most photographed cabins
        photo_counts = db.query(
            Cabin.id,
            Cabin.name,
            func.count(Photo.id).label("photo_count")
        ).join(Photo).group_by(Cabin.id).order_by(
            func.count(Photo.id).desc()
        ).limit(10).all()

        # Most reviewed cabins
        review_counts = db.query(
            Cabin.id,
            Cabin.name,
            func.count(Review.id).label("review_count")
        ).join(Review).group_by(Cabin.id).order_by(
            func.count(Review.id).desc()
        ).limit(10).all()

        return {
            "best_overall": [
                {"cabin_id": c[0], "cabin_name": c[1], "avg_rating": round(c[2], 2)}
                for c in best_cabins
            ],
            "best_value": value_scores[:10],
            "most_photographed": [
                {"cabin_id": c[0], "cabin_name": c[1], "photo_count": c[2]}
                for c in photo_counts
            ],
            "most_reviewed": [
                {"cabin_id": c[0], "cabin_name": c[1], "review_count": c[2]}
                for c in review_counts
            ],
        }

    @staticmethod
    def get_trends(db: Session, months: int = 12) -> dict:
        """Get trend analysis"""
        cutoff_date = datetime.now() - timedelta(days=months * 30)

        # Trips over time
        trips_by_month = db.query(
            func.strftime("%Y-%m", Trip.actual_checkin).label("month"),
            func.count(Trip.id).label("count")
        ).filter(
            Trip.status == TripStatus.COMPLETED,
            Trip.actual_checkin >= cutoff_date
        ).group_by("month").order_by("month").all()

        # Spending over time
        spending_by_month = db.query(
            func.strftime("%Y-%m", Trip.actual_checkin).label("month"),
            func.sum(Trip.actual_cost).label("total")
        ).filter(
            Trip.status == TripStatus.COMPLETED,
            Trip.actual_checkin >= cutoff_date
        ).group_by("month").order_by("month").all()

        # Ratings over time
        ratings_by_month = db.query(
            func.strftime("%Y-%m", Review.checkin_date).label("month"),
            func.avg(Review.overall_rating).label("avg_rating")
        ).filter(
            Review.checkin_date >= cutoff_date
        ).group_by("month").order_by("month").all()

        return {
            "trips_by_month": [
                {"month": t[0], "count": t[1]} for t in trips_by_month
            ],
            "spending_by_month": [
                {"month": s[0], "total": float(s[1] or 0)} for s in spending_by_month
            ],
            "ratings_by_month": [
                {"month": r[0], "avg_rating": round(r[1], 2)} for r in ratings_by_month
            ],
        }

    @staticmethod
    def get_activity_stats(db: Session) -> dict:
        """Get activity statistics"""
        # Total activities
        total_activities = db.query(func.count(ActivityLog.id)).scalar()

        # Activities by type
        by_type = db.query(
            ActivityLog.activity_type,
            func.count(ActivityLog.id).label("count")
        ).group_by(ActivityLog.activity_type).all()

        # Total hiking miles
        hiking_miles = db.query(
            func.sum(ActivityLog.distance)
        ).filter(
            ActivityLog.activity_type == "hike"
        ).scalar()

        # Total running miles
        running_miles = db.query(
            func.sum(ActivityLog.distance)
        ).filter(
            ActivityLog.activity_type == "run"
        ).scalar()

        # Top rated activities
        top_activities = db.query(
            ActivityLog.name,
            ActivityLog.activity_type,
            func.avg(ActivityLog.rating).label("avg_rating"),
            func.count(ActivityLog.id).label("times_done")
        ).filter(
            ActivityLog.rating.isnot(None)
        ).group_by(ActivityLog.name).order_by(
            func.avg(ActivityLog.rating).desc()
        ).limit(10).all()

        return {
            "total_activities": total_activities or 0,
            "by_type": {str(t[0].value): t[1] for t in by_type},
            "total_hiking_miles": float(hiking_miles or 0),
            "total_running_miles": float(running_miles or 0),
            "top_rated": [
                {
                    "name": a[0],
                    "type": str(a[1].value),
                    "avg_rating": round(a[2], 2),
                    "times_done": a[3]
                }
                for a in top_activities
            ],
        }
