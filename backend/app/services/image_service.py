"""
Image processing service for cabin photos
"""
from typing import BinaryIO, Tuple, Optional
from io import BytesIO
from PIL import Image
import hashlib
from datetime import datetime
from minio import Minio
from minio.error import S3Error

from app.core.config import settings


class ImageService:
    """Service for image processing and storage"""

    def __init__(self):
        """Initialize MinIO client"""
        self.client = Minio(
            settings.MINIO_ENDPOINT,
            access_key=settings.MINIO_ACCESS_KEY,
            secret_key=settings.MINIO_SECRET_KEY,
            secure=settings.MINIO_USE_SSL,
        )
        self.bucket_name = settings.MINIO_BUCKET_NAME
        self._ensure_bucket_exists()

    def _ensure_bucket_exists(self):
        """Ensure the bucket exists"""
        try:
            if not self.client.bucket_exists(self.bucket_name):
                self.client.make_bucket(self.bucket_name)
                # Set public read policy for images
                policy = {
                    "Version": "2012-10-17",
                    "Statement": [
                        {
                            "Effect": "Allow",
                            "Principal": {"AWS": "*"},
                            "Action": ["s3:GetObject"],
                            "Resource": [f"arn:aws:s3:::{self.bucket_name}/*"],
                        }
                    ],
                }
                import json
                self.client.set_bucket_policy(self.bucket_name, json.dumps(policy))
        except S3Error as e:
            print(f"Error ensuring bucket exists: {e}")

    def generate_storage_key(self, filename: str, cabin_id: int) -> str:
        """
        Generate a unique storage key for an image
        Format: cabins/{cabin_id}/{timestamp}_{hash}_{filename}
        """
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_hash = hashlib.md5(f"{filename}{timestamp}".encode()).hexdigest()[:8]
        safe_filename = filename.replace(" ", "_")
        return f"cabins/{cabin_id}/{timestamp}_{file_hash}_{safe_filename}"

    def process_image(
        self, image_data: BinaryIO, target_size: int, maintain_aspect: bool = True
    ) -> BytesIO:
        """
        Process and resize an image

        Args:
            image_data: Image file data
            target_size: Target size (width for landscape, height for portrait)
            maintain_aspect: Whether to maintain aspect ratio

        Returns:
            Processed image as BytesIO
        """
        # Open image
        img = Image.open(image_data)

        # Convert RGBA to RGB if necessary
        if img.mode == "RGBA":
            background = Image.new("RGB", img.size, (255, 255, 255))
            background.paste(img, mask=img.split()[3])
            img = background
        elif img.mode != "RGB":
            img = img.convert("RGB")

        # Auto-rotate based on EXIF orientation
        try:
            from PIL import ImageOps
            img = ImageOps.exif_transpose(img)
        except Exception:
            pass

        # Resize
        if maintain_aspect:
            img.thumbnail((target_size, target_size), Image.Resampling.LANCZOS)
        else:
            img = img.resize((target_size, target_size), Image.Resampling.LANCZOS)

        # Save to BytesIO
        output = BytesIO()
        img.save(output, format="JPEG", quality=settings.IMAGE_QUALITY, optimize=True)
        output.seek(0)

        return output

    def extract_exif(self, image_data: BinaryIO) -> dict:
        """Extract EXIF data from image"""
        try:
            img = Image.open(image_data)
            exif_data = img._getexif() if hasattr(img, "_getexif") else None
            image_data.seek(0)  # Reset stream position

            if exif_data:
                # Convert to readable format
                from PIL.ExifTags import TAGS
                readable_exif = {}
                for tag_id, value in exif_data.items():
                    tag = TAGS.get(tag_id, tag_id)
                    readable_exif[tag] = str(value)
                return readable_exif
        except Exception as e:
            print(f"Error extracting EXIF: {e}")

        return {}

    def get_image_dimensions(self, image_data: BinaryIO) -> Tuple[int, int]:
        """Get image dimensions"""
        img = Image.open(image_data)
        dimensions = img.size
        image_data.seek(0)
        return dimensions

    def upload_image(
        self,
        image_data: BinaryIO,
        storage_key: str,
        content_type: str = "image/jpeg"
    ) -> str:
        """
        Upload image to MinIO

        Returns:
            URL of uploaded image
        """
        try:
            # Get size
            image_data.seek(0, 2)  # Seek to end
            size = image_data.tell()
            image_data.seek(0)  # Seek back to start

            # Upload
            self.client.put_object(
                self.bucket_name,
                storage_key,
                image_data,
                size,
                content_type=content_type,
            )

            # Generate URL
            if settings.ENVIRONMENT == "production":
                # Use CDN or custom domain
                return f"https://cdn.yourdomain.com/{storage_key}"
            else:
                # Development: direct MinIO URL
                return f"http://{settings.MINIO_ENDPOINT}/{self.bucket_name}/{storage_key}"

        except S3Error as e:
            raise Exception(f"Failed to upload image: {e}")

    def delete_image(self, storage_key: str):
        """Delete image from MinIO"""
        try:
            self.client.remove_object(self.bucket_name, storage_key)
        except S3Error as e:
            print(f"Error deleting image: {e}")

    def process_and_upload_variants(
        self,
        original_data: BinaryIO,
        base_key: str,
        cabin_id: int
    ) -> dict:
        """
        Process and upload all image variants

        Returns:
            Dict with URLs for all variants
        """
        variants = {}

        # Upload original
        original_data.seek(0)
        original_key = f"{base_key}_original.jpg"
        variants["original"] = self.upload_image(original_data, original_key)

        # Create and upload thumbnail
        original_data.seek(0)
        thumbnail = self.process_image(original_data, settings.THUMBNAIL_SIZE)
        thumbnail_key = f"{base_key}_thumbnail.jpg"
        variants["thumbnail"] = self.upload_image(thumbnail, thumbnail_key)

        # Create and upload medium
        original_data.seek(0)
        medium = self.process_image(original_data, settings.MEDIUM_SIZE)
        medium_key = f"{base_key}_medium.jpg"
        variants["medium"] = self.upload_image(medium, medium_key)

        # Create and upload large
        original_data.seek(0)
        large = self.process_image(original_data, settings.LARGE_SIZE)
        large_key = f"{base_key}_large.jpg"
        variants["large"] = self.upload_image(large, large_key)

        return variants


# Create singleton instance
image_service = ImageService()
