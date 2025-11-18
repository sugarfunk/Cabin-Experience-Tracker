"""
Cabin service - Business logic for cabin operations
"""
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_, func
from geoalchemy2.functions import ST_MakePoint, ST_Distance, ST_GeogFromText
from slugify import slugify

from app.models.cabin import Cabin
from app.models.review import Review
from app.models.photo import Photo
from app.schemas.cabin import CabinCreate, CabinUpdate, CabinFilter


class CabinService:
    """Service for cabin operations"""

    @staticmethod
    def create_cabin(db: Session, cabin_data: CabinCreate) -> Cabin:
        """Create a new cabin"""
        cabin_dict = cabin_data.model_dump(exclude={"latitude", "longitude"})

        # Generate slug
        cabin_dict["slug"] = slugify(cabin_data.name)

        # Ensure unique slug
        base_slug = cabin_dict["slug"]
        counter = 1
        while db.query(Cabin).filter(Cabin.slug == cabin_dict["slug"]).first():
            cabin_dict["slug"] = f"{base_slug}-{counter}"
            counter += 1

        # Create cabin instance
        cabin = Cabin(**cabin_dict)

        # Set coordinates if provided
        if cabin_data.latitude is not None and cabin_data.longitude is not None:
            cabin.coordinates = f"POINT({cabin_data.longitude} {cabin_data.latitude})"

        db.add(cabin)
        db.commit()
        db.refresh(cabin)
        return cabin

    @staticmethod
    def get_cabin(db: Session, cabin_id: int) -> Optional[Cabin]:
        """Get a cabin by ID"""
        return db.query(Cabin).filter(Cabin.id == cabin_id).first()

    @staticmethod
    def get_cabin_by_slug(db: Session, slug: str) -> Optional[Cabin]:
        """Get a cabin by slug"""
        return db.query(Cabin).filter(Cabin.slug == slug).first()

    @staticmethod
    def get_cabins(
        db: Session,
        filters: Optional[CabinFilter] = None
    ) -> Tuple[List[Cabin], int]:
        """
        Get cabins with optional filtering and pagination
        Returns: (cabins, total_count)
        """
        query = db.query(Cabin)

        # Apply filters
        if filters:
            if filters.search:
                search_term = f"%{filters.search}%"
                query = query.filter(
                    or_(
                        Cabin.name.ilike(search_term),
                        Cabin.nickname.ilike(search_term),
                        Cabin.description.ilike(search_term),
                        Cabin.zone.ilike(search_term),
                        Cabin.region.ilike(search_term),
                    )
                )

            if filters.zone:
                query = query.filter(Cabin.zone == filters.zone)

            if filters.state:
                query = query.filter(Cabin.state == filters.state)

            if filters.region:
                query = query.filter(Cabin.region == filters.region)

            if filters.min_bedrooms is not None:
                query = query.filter(Cabin.bedrooms >= filters.min_bedrooms)

            if filters.max_bedrooms is not None:
                query = query.filter(Cabin.bedrooms <= filters.max_bedrooms)

            if filters.min_bathrooms is not None:
                query = query.filter(Cabin.bathrooms >= filters.min_bathrooms)

            if filters.pet_friendly is not None:
                query = query.filter(Cabin.pet_friendly == filters.pet_friendly)

            if filters.amenities:
                # Check if cabin has all required amenities
                for amenity in filters.amenities:
                    query = query.filter(Cabin.amenities.contains([amenity]))

            if filters.bookmarked is not None:
                query = query.filter(Cabin.bookmarked == filters.bookmarked)

            if filters.wishlist is not None:
                query = query.filter(Cabin.wishlist == filters.wishlist)

            if filters.min_price is not None:
                query = query.filter(Cabin.price_per_night_min >= filters.min_price)

            if filters.max_price is not None:
                query = query.filter(Cabin.price_per_night_max <= filters.max_price)

            # Distance filter (if coordinates are set)
            if filters.max_distance is not None:
                # This would require home coordinates to be set
                # For now, we'll filter by distance_from_home if it's stored
                query = query.filter(Cabin.distance_from_home <= filters.max_distance)

            # Rating filter (requires join with reviews)
            if filters.min_rating is not None:
                query = query.join(Review).group_by(Cabin.id).having(
                    func.avg(Review.overall_rating) >= filters.min_rating
                )

        # Get total count before pagination
        total_count = query.count()

        # Apply sorting
        if filters:
            if filters.sort_by == "name":
                query = query.order_by(
                    Cabin.name.desc() if filters.sort_order == "desc" else Cabin.name.asc()
                )
            elif filters.sort_by == "distance":
                query = query.order_by(
                    Cabin.distance_from_home.desc() if filters.sort_order == "desc"
                    else Cabin.distance_from_home.asc()
                )
            else:  # default: created_at
                query = query.order_by(
                    Cabin.created_at.desc() if filters.sort_order == "desc"
                    else Cabin.created_at.asc()
                )

            # Apply pagination
            query = query.offset(filters.skip).limit(filters.limit)
        else:
            query = query.order_by(Cabin.created_at.desc())

        cabins = query.all()
        return cabins, total_count

    @staticmethod
    def update_cabin(db: Session, cabin_id: int, cabin_data: CabinUpdate) -> Optional[Cabin]:
        """Update a cabin"""
        cabin = db.query(Cabin).filter(Cabin.id == cabin_id).first()
        if not cabin:
            return None

        # Update fields
        update_data = cabin_data.model_dump(exclude_unset=True, exclude={"latitude", "longitude"})
        for field, value in update_data.items():
            setattr(cabin, field, value)

        # Update coordinates if provided
        if cabin_data.latitude is not None and cabin_data.longitude is not None:
            cabin.coordinates = f"POINT({cabin_data.longitude} {cabin_data.latitude})"

        # Update slug if name changed
        if "name" in update_data:
            cabin.slug = slugify(update_data["name"])

        db.commit()
        db.refresh(cabin)
        return cabin

    @staticmethod
    def delete_cabin(db: Session, cabin_id: int) -> bool:
        """Delete a cabin"""
        cabin = db.query(Cabin).filter(Cabin.id == cabin_id).first()
        if not cabin:
            return False

        db.delete(cabin)
        db.commit()
        return True

    @staticmethod
    def get_cabin_stats(db: Session, cabin_id: int) -> dict:
        """Get statistics for a cabin"""
        cabin = db.query(Cabin).filter(Cabin.id == cabin_id).first()
        if not cabin:
            return None

        # Get photo count
        photo_count = db.query(func.count(Photo.id)).filter(Photo.cabin_id == cabin_id).scalar()

        # Get review count and average rating
        review_stats = db.query(
            func.count(Review.id),
            func.avg(Review.overall_rating)
        ).filter(Review.cabin_id == cabin_id).first()

        return {
            "photo_count": photo_count or 0,
            "review_count": review_stats[0] or 0,
            "average_rating": float(review_stats[1]) if review_stats[1] else None,
        }

    @staticmethod
    def get_nearby_cabins(db: Session, cabin_id: int, limit: int = 5) -> List[Cabin]:
        """Get nearby cabins based on location"""
        cabin = db.query(Cabin).filter(Cabin.id == cabin_id).first()
        if not cabin or not cabin.coordinates:
            return []

        # Query cabins ordered by distance
        # This is a simplified version - PostGIS has more advanced spatial queries
        query = db.query(Cabin).filter(
            Cabin.id != cabin_id,
            Cabin.coordinates.isnot(None)
        )

        # If same zone, prioritize those
        if cabin.zone:
            query = query.filter(Cabin.zone == cabin.zone)

        return query.limit(limit).all()
