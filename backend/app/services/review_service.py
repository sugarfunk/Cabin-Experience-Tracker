"""
Review service - Business logic for review operations
"""
from typing import List, Optional, Tuple
from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.review import Review
from app.models.rating import Rating, RatingCategory
from app.schemas.review import ReviewCreate, ReviewUpdate, RatingCreate


class ReviewService:
    """Service for review operations"""

    @staticmethod
    def create_review(db: Session, review_data: ReviewCreate) -> Review:
        """Create a new review with ratings"""
        # Extract ratings from review data
        ratings_data = review_data.ratings
        review_dict = review_data.model_dump(exclude={"ratings"})

        # Create review
        review = Review(**review_dict)
        db.add(review)
        db.flush()  # Get review ID without committing

        # Create ratings
        for rating_data in ratings_data:
            rating = Rating(
                review_id=review.id,
                category=rating_data.category,
                score=rating_data.score,
                notes=rating_data.notes,
            )
            db.add(rating)

        db.commit()
        db.refresh(review)
        return review

    @staticmethod
    def get_review(db: Session, review_id: int) -> Optional[Review]:
        """Get a review by ID"""
        return db.query(Review).filter(Review.id == review_id).first()

    @staticmethod
    def get_reviews(
        db: Session,
        cabin_id: Optional[int] = None,
        skip: int = 0,
        limit: int = 20
    ) -> Tuple[List[Review], int]:
        """Get reviews with optional filtering"""
        query = db.query(Review)

        if cabin_id:
            query = query.filter(Review.cabin_id == cabin_id)

        # Get total count
        total_count = query.count()

        # Apply pagination and ordering
        query = query.order_by(Review.created_at.desc())
        query = query.offset(skip).limit(limit)

        reviews = query.all()
        return reviews, total_count

    @staticmethod
    def update_review(
        db: Session,
        review_id: int,
        review_data: ReviewUpdate
    ) -> Optional[Review]:
        """Update a review"""
        review = db.query(Review).filter(Review.id == review_id).first()
        if not review:
            return None

        # Update fields
        update_data = review_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(review, field, value)

        db.commit()
        db.refresh(review)
        return review

    @staticmethod
    def delete_review(db: Session, review_id: int) -> bool:
        """Delete a review"""
        review = db.query(Review).filter(Review.id == review_id).first()
        if not review:
            return False

        db.delete(review)
        db.commit()
        return True

    @staticmethod
    def add_rating(
        db: Session,
        review_id: int,
        rating_data: RatingCreate
    ) -> Rating:
        """Add a rating to a review"""
        # Check if review exists
        review = db.query(Review).filter(Review.id == review_id).first()
        if not review:
            raise ValueError("Review not found")

        # Create rating
        rating = Rating(
            review_id=review_id,
            category=rating_data.category,
            score=rating_data.score,
            notes=rating_data.notes,
        )
        db.add(rating)
        db.commit()
        db.refresh(rating)
        return rating

    @staticmethod
    def update_rating(
        db: Session,
        rating_id: int,
        score: Optional[float] = None,
        notes: Optional[str] = None
    ) -> Optional[Rating]:
        """Update a rating"""
        rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not rating:
            return None

        if score is not None:
            rating.score = score
        if notes is not None:
            rating.notes = notes

        db.commit()
        db.refresh(rating)
        return rating

    @staticmethod
    def delete_rating(db: Session, rating_id: int) -> bool:
        """Delete a rating"""
        rating = db.query(Rating).filter(Rating.id == rating_id).first()
        if not rating:
            return False

        db.delete(rating)
        db.commit()
        return True

    @staticmethod
    def get_cabin_review_stats(db: Session, cabin_id: int) -> dict:
        """Get review statistics for a cabin"""
        reviews = db.query(Review).filter(Review.cabin_id == cabin_id).all()

        if not reviews:
            return {
                "total_reviews": 0,
                "average_rating": None,
                "would_return_yes": 0,
                "would_return_no": 0,
                "would_return_maybe": 0,
                "by_season": {},
                "category_averages": {},
            }

        # Basic stats
        total_reviews = len(reviews)
        average_rating = sum(r.overall_rating for r in reviews) / total_reviews

        # Would return stats
        would_return_counts = {
            "yes": sum(1 for r in reviews if r.would_return == "yes"),
            "no": sum(1 for r in reviews if r.would_return == "no"),
            "maybe": sum(1 for r in reviews if r.would_return == "maybe"),
        }

        # By season
        by_season = {}
        for review in reviews:
            if review.season:
                by_season[review.season] = by_season.get(review.season, 0) + 1

        # Category averages
        category_averages = {}
        for category in RatingCategory:
            ratings = (
                db.query(Rating)
                .join(Review)
                .filter(Review.cabin_id == cabin_id, Rating.category == category)
                .all()
            )
            if ratings:
                avg = sum(r.score for r in ratings) / len(ratings)
                category_averages[category.value] = round(avg, 2)

        return {
            "total_reviews": total_reviews,
            "average_rating": round(average_rating, 2),
            "would_return_yes": would_return_counts["yes"],
            "would_return_no": would_return_counts["no"],
            "would_return_maybe": would_return_counts["maybe"],
            "by_season": by_season,
            "category_averages": category_averages,
        }

    @staticmethod
    def get_all_rating_categories() -> List[dict]:
        """Get all available rating categories with descriptions"""
        categories = []

        category_descriptions = {
            # The Cabin Itself
            RatingCategory.OVERALL_SATISFACTION: "Overall satisfaction with the stay",
            RatingCategory.CLEANLINESS: "How clean was the cabin",
            RatingCategory.COMFORT: "Comfort of beds and furniture",
            RatingCategory.DECOR: "Interior design and aesthetics",
            RatingCategory.KITCHEN_QUALITY: "Kitchen appliances and equipment",
            RatingCategory.BATHROOM_QUALITY: "Bathroom condition and amenities",
            RatingCategory.TEMPERATURE_CONTROL: "Heating and cooling systems",
            RatingCategory.LIGHTING: "Natural and artificial lighting",
            RatingCategory.STORAGE_SPACE: "Closets and storage availability",
            RatingCategory.WIFI_QUALITY: "Internet connectivity",
            RatingCategory.CELL_SERVICE: "Mobile phone reception",
            RatingCategory.TV_ENTERTAINMENT: "TV and entertainment options",
            RatingCategory.BED_COMFORT: "Bed comfort specifically",

            # Outdoor Space & Amenities
            RatingCategory.DECK_PATIO_QUALITY: "Deck or patio condition and usability",
            RatingCategory.HOT_TUB: "Hot tub quality and maintenance",
            RatingCategory.FIRE_PIT: "Fire pit availability and condition",
            RatingCategory.GRILL_QUALITY: "Grill quality and cleanliness",
            RatingCategory.OUTDOOR_SEATING: "Outdoor furniture and seating",
            RatingCategory.PRIVACY: "Privacy from neighbors",
            RatingCategory.PARKING_CONVENIENCE: "Parking ease and proximity",

            # Views & Setting
            RatingCategory.MOUNTAIN_VIEWS: "Quality of mountain views",
            RatingCategory.NATURE_IMMERSION: "Forest and nature surroundings",
            RatingCategory.SUNRISE_SUNSET: "Sunrise and sunset viewing",
            RatingCategory.NIGHT_SKY: "Stargazing opportunities",
            RatingCategory.WILDLIFE_SIGHTINGS: "Wildlife viewing opportunities",
            RatingCategory.NOISE_LEVEL: "Peacefulness and quiet",
            RatingCategory.SEASONAL_BEAUTY: "Seasonal scenery",

            # Nearby Activities
            RatingCategory.HIKING_ACCESS: "Distance to hiking trailheads",
            RatingCategory.HIKING_QUALITY: "Quality of nearby hiking trails",
            RatingCategory.RUNNING_ROUTES: "Running route availability",
            RatingCategory.TOWN_PROXIMITY: "Distance to restaurants and shops",
            RatingCategory.WATERFALLS_NEARBY: "Nearby waterfall access",
            RatingCategory.SCENIC_DRIVES: "Scenic drive opportunities",
            RatingCategory.OTHER_ACTIVITIES: "Other activities available",

            # Value & Logistics
            RatingCategory.VALUE_FOR_MONEY: "Value for the price paid",
            RatingCategory.CHECKIN_CHECKOUT: "Ease of check-in and checkout",
            RatingCategory.HOST_RESPONSIVENESS: "Host communication and responsiveness",
            RatingCategory.LISTING_ACCURACY: "How accurate was the listing",
            RatingCategory.NO_HIDDEN_FEES: "Transparency of fees",
            RatingCategory.PET_ACCOMMODATION: "Pet-friendliness",

            # Anxiety-Friendly Features
            RatingCategory.SENSE_OF_SECURITY: "Feeling of safety and security",
            RatingCategory.ISOLATION_LEVEL: "Balance of privacy vs. too remote",
            RatingCategory.EASY_NAVIGATION: "Ease of finding the cabin",
            RatingCategory.CLEAR_INSTRUCTIONS: "Clarity of host instructions",
            RatingCategory.EMERGENCY_ACCESS: "Access to help if needed",
        }

        for category in RatingCategory:
            categories.append({
                "value": category.value,
                "label": category.value.replace("_", " ").title(),
                "description": category_descriptions.get(category, ""),
            })

        return categories
