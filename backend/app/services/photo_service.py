"""
Photo service - Business logic for photo operations
"""
from typing import List, Optional, BinaryIO
from sqlalchemy.orm import Session
from datetime import datetime

from app.models.photo import Photo
from app.services.image_service import image_service


class PhotoService:
    """Service for photo operations"""

    @staticmethod
    def create_photo(
        db: Session,
        cabin_id: int,
        image_data: BinaryIO,
        filename: str,
        category: Optional[str] = None,
        tags: Optional[List[str]] = None,
        caption: Optional[str] = None,
        trip_id: Optional[int] = None,
    ) -> Photo:
        """
        Create a new photo record and upload image

        This handles immediate upload. For background processing,
        use the Celery task instead.
        """
        # Generate storage key
        storage_key = image_service.generate_storage_key(filename, cabin_id)

        # Get image dimensions
        width, height = image_service.get_image_dimensions(image_data)

        # Extract EXIF data
        exif_data = image_service.extract_exif(image_data)

        # Process and upload all variants
        image_data.seek(0)
        urls = image_service.process_and_upload_variants(
            image_data, storage_key, cabin_id
        )

        # Determine file size
        image_data.seek(0, 2)
        file_size = image_data.tell()

        # Create photo record
        photo = Photo(
            cabin_id=cabin_id,
            trip_id=trip_id,
            original_filename=filename,
            storage_key=storage_key,
            url_original=urls["original"],
            url_large=urls["large"],
            url_medium=urls["medium"],
            url_thumbnail=urls["thumbnail"],
            file_size=file_size,
            width=width,
            height=height,
            format="JPEG",
            exif_data=exif_data,
            category=category or "other",
            tags=tags or [],
            caption=caption,
            processed_at=datetime.utcnow(),
        )

        db.add(photo)
        db.commit()
        db.refresh(photo)

        return photo

    @staticmethod
    def get_photo(db: Session, photo_id: int) -> Optional[Photo]:
        """Get a photo by ID"""
        return db.query(Photo).filter(Photo.id == photo_id).first()

    @staticmethod
    def get_cabin_photos(
        db: Session,
        cabin_id: int,
        category: Optional[str] = None,
        skip: int = 0,
        limit: int = 100,
    ) -> List[Photo]:
        """Get photos for a cabin"""
        query = db.query(Photo).filter(Photo.cabin_id == cabin_id)

        if category:
            query = query.filter(Photo.category == category)

        query = query.order_by(Photo.display_order, Photo.uploaded_at.desc())
        query = query.offset(skip).limit(limit)

        return query.all()

    @staticmethod
    def update_photo(
        db: Session,
        photo_id: int,
        category: Optional[str] = None,
        tags: Optional[List[str]] = None,
        caption: Optional[str] = None,
        description: Optional[str] = None,
        display_order: Optional[int] = None,
        is_featured: Optional[bool] = None,
        is_cover: Optional[bool] = None,
    ) -> Optional[Photo]:
        """Update photo metadata"""
        photo = db.query(Photo).filter(Photo.id == photo_id).first()
        if not photo:
            return None

        if category is not None:
            photo.category = category
        if tags is not None:
            photo.tags = tags
        if caption is not None:
            photo.caption = caption
        if description is not None:
            photo.description = description
        if display_order is not None:
            photo.display_order = display_order
        if is_featured is not None:
            photo.is_featured = is_featured
        if is_cover is not None:
            # If setting as cover, unset other covers for this cabin
            if is_cover:
                db.query(Photo).filter(
                    Photo.cabin_id == photo.cabin_id, Photo.id != photo_id
                ).update({"is_cover": False})
            photo.is_cover = is_cover

        db.commit()
        db.refresh(photo)
        return photo

    @staticmethod
    def delete_photo(db: Session, photo_id: int) -> bool:
        """Delete a photo"""
        photo = db.query(Photo).filter(Photo.id == photo_id).first()
        if not photo:
            return False

        # Delete from storage
        try:
            image_service.delete_image(f"{photo.storage_key}_original.jpg")
            image_service.delete_image(f"{photo.storage_key}_large.jpg")
            image_service.delete_image(f"{photo.storage_key}_medium.jpg")
            image_service.delete_image(f"{photo.storage_key}_thumbnail.jpg")
        except Exception as e:
            print(f"Error deleting images from storage: {e}")

        # Delete from database
        db.delete(photo)
        db.commit()
        return True

    @staticmethod
    def get_cover_photo(db: Session, cabin_id: int) -> Optional[Photo]:
        """Get the cover photo for a cabin"""
        return (
            db.query(Photo)
            .filter(Photo.cabin_id == cabin_id, Photo.is_cover == True)
            .first()
        )

    @staticmethod
    def get_featured_photos(db: Session, cabin_id: int) -> List[Photo]:
        """Get featured photos for a cabin"""
        return (
            db.query(Photo)
            .filter(Photo.cabin_id == cabin_id, Photo.is_featured == True)
            .order_by(Photo.display_order)
            .all()
        )

    @staticmethod
    def reorder_photos(db: Session, photo_orders: dict) -> bool:
        """
        Reorder photos

        Args:
            photo_orders: Dict of {photo_id: display_order}
        """
        try:
            for photo_id, order in photo_orders.items():
                photo = db.query(Photo).filter(Photo.id == photo_id).first()
                if photo:
                    photo.display_order = order

            db.commit()
            return True
        except Exception as e:
            db.rollback()
            print(f"Error reordering photos: {e}")
            return False
