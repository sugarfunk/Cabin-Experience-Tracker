"""
Cabin API routes
"""
from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.cabin import (
    CabinCreate,
    CabinUpdate,
    CabinResponse,
    CabinListResponse,
    CabinFilter,
)
from app.services.cabin_service import CabinService
from app.models.cabin import Cabin

router = APIRouter()


def enhance_cabin_response(cabin: Cabin, db: Session) -> dict:
    """Enhance cabin with computed fields"""
    stats = CabinService.get_cabin_stats(db, cabin.id)

    cabin_dict = {
        "id": cabin.id,
        "name": cabin.name,
        "nickname": cabin.nickname,
        "slug": cabin.slug,
        "state": cabin.state,
        "region": cabin.region,
        "town": cabin.town,
        "nearest_town": cabin.nearest_town,
        "distance_to_town": cabin.distance_to_town,
        "mountain_range": cabin.mountain_range,
        "zone": cabin.zone,
        "elevation": cabin.elevation,
        "distance_from_home": cabin.distance_from_home,
        "driving_time_from_home": cabin.driving_time_from_home,
        "booking_platform": cabin.booking_platform,
        "listing_url": cabin.listing_url,
        "external_id": cabin.external_id,
        "bedrooms": cabin.bedrooms,
        "bathrooms": cabin.bathrooms,
        "max_occupancy": cabin.max_occupancy,
        "square_feet": cabin.square_feet,
        "pet_friendly": cabin.pet_friendly,
        "accessibility_features": cabin.accessibility_features or [],
        "amenities": cabin.amenities or [],
        "price_per_night_min": cabin.price_per_night_min,
        "price_per_night_max": cabin.price_per_night_max,
        "typical_cleaning_fee": cabin.typical_cleaning_fee,
        "description": cabin.description,
        "owner_notes": cabin.owner_notes,
        "active": cabin.active,
        "bookmarked": cabin.bookmarked,
        "wishlist": cabin.wishlist,
        "created_at": cabin.created_at,
        "updated_at": cabin.updated_at,
        "latitude": None,
        "longitude": None,
        **stats
    }

    # Extract coordinates if present
    if cabin.coordinates:
        # coordinates is stored as WKB, we need to parse it
        # For now, we'll leave it as None and handle in a separate endpoint
        pass

    return cabin_dict


@router.post("/", response_model=CabinResponse, status_code=201)
def create_cabin(
    cabin: CabinCreate,
    db: Session = Depends(get_db)
):
    """
    Create a new cabin
    """
    try:
        new_cabin = CabinService.create_cabin(db, cabin)
        return enhance_cabin_response(new_cabin, db)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/", response_model=dict)
def get_cabins(
    search: str = Query(None, description="Search term"),
    zone: str = Query(None, description="Filter by zone"),
    state: str = Query(None, description="Filter by state"),
    region: str = Query(None, description="Filter by region"),
    min_bedrooms: int = Query(None, ge=0, description="Minimum bedrooms"),
    max_bedrooms: int = Query(None, ge=0, description="Maximum bedrooms"),
    min_bathrooms: float = Query(None, ge=0, description="Minimum bathrooms"),
    pet_friendly: bool = Query(None, description="Pet friendly only"),
    min_rating: float = Query(None, ge=1, le=5, description="Minimum average rating"),
    max_distance: float = Query(None, ge=0, description="Maximum distance from home (miles)"),
    min_price: float = Query(None, ge=0, description="Minimum price per night"),
    max_price: float = Query(None, ge=0, description="Maximum price per night"),
    bookmarked: bool = Query(None, description="Show bookmarked only"),
    wishlist: bool = Query(None, description="Show wishlist only"),
    skip: int = Query(0, ge=0, description="Skip N cabins"),
    limit: int = Query(20, ge=1, le=100, description="Limit results"),
    sort_by: str = Query("created_at", regex="^(created_at|name|rating|distance|price)$"),
    sort_order: str = Query("desc", regex="^(asc|desc)$"),
    db: Session = Depends(get_db)
):
    """
    Get all cabins with optional filtering
    """
    filters = CabinFilter(
        search=search,
        zone=zone,
        state=state,
        region=region,
        min_bedrooms=min_bedrooms,
        max_bedrooms=max_bedrooms,
        min_bathrooms=min_bathrooms,
        pet_friendly=pet_friendly,
        min_rating=min_rating,
        max_distance=max_distance,
        min_price=min_price,
        max_price=max_price,
        bookmarked=bookmarked,
        wishlist=wishlist,
        skip=skip,
        limit=limit,
        sort_by=sort_by,
        sort_order=sort_order,
    )

    cabins, total_count = CabinService.get_cabins(db, filters)

    # Enhance each cabin with stats
    cabin_list = []
    for cabin in cabins:
        stats = CabinService.get_cabin_stats(db, cabin.id)
        cabin_dict = {
            "id": cabin.id,
            "name": cabin.name,
            "nickname": cabin.nickname,
            "slug": cabin.slug,
            "zone": cabin.zone,
            "state": cabin.state,
            "region": cabin.region,
            "bedrooms": cabin.bedrooms,
            "bathrooms": cabin.bathrooms,
            "pet_friendly": cabin.pet_friendly,
            "bookmarked": cabin.bookmarked,
            "wishlist": cabin.wishlist,
            "distance_from_home": cabin.distance_from_home,
            "latitude": None,
            "longitude": None,
            "cover_photo_url": None,
            **stats
        }
        cabin_list.append(cabin_dict)

    return {
        "cabins": cabin_list,
        "total": total_count,
        "skip": skip,
        "limit": limit,
    }


@router.get("/{cabin_id}", response_model=CabinResponse)
def get_cabin(
    cabin_id: int,
    db: Session = Depends(get_db)
):
    """
    Get a specific cabin by ID
    """
    cabin = CabinService.get_cabin(db, cabin_id)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    return enhance_cabin_response(cabin, db)


@router.get("/slug/{slug}", response_model=CabinResponse)
def get_cabin_by_slug(
    slug: str,
    db: Session = Depends(get_db)
):
    """
    Get a specific cabin by slug
    """
    cabin = CabinService.get_cabin_by_slug(db, slug)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    return enhance_cabin_response(cabin, db)


@router.put("/{cabin_id}", response_model=CabinResponse)
def update_cabin(
    cabin_id: int,
    cabin_update: CabinUpdate,
    db: Session = Depends(get_db)
):
    """
    Update a cabin
    """
    cabin = CabinService.update_cabin(db, cabin_id, cabin_update)
    if not cabin:
        raise HTTPException(status_code=404, detail="Cabin not found")

    return enhance_cabin_response(cabin, db)


@router.delete("/{cabin_id}", status_code=204)
def delete_cabin(
    cabin_id: int,
    db: Session = Depends(get_db)
):
    """
    Delete a cabin
    """
    success = CabinService.delete_cabin(db, cabin_id)
    if not success:
        raise HTTPException(status_code=404, detail="Cabin not found")

    return None


@router.get("/{cabin_id}/nearby", response_model=List[CabinListResponse])
def get_nearby_cabins(
    cabin_id: int,
    limit: int = Query(5, ge=1, le=20),
    db: Session = Depends(get_db)
):
    """
    Get nearby cabins
    """
    nearby = CabinService.get_nearby_cabins(db, cabin_id, limit)

    nearby_list = []
    for cabin in nearby:
        stats = CabinService.get_cabin_stats(db, cabin.id)
        cabin_dict = {
            "id": cabin.id,
            "name": cabin.name,
            "nickname": cabin.nickname,
            "slug": cabin.slug,
            "zone": cabin.zone,
            "state": cabin.state,
            "region": cabin.region,
            "bedrooms": cabin.bedrooms,
            "bathrooms": cabin.bathrooms,
            "pet_friendly": cabin.pet_friendly,
            "bookmarked": cabin.bookmarked,
            "wishlist": cabin.wishlist,
            "distance_from_home": cabin.distance_from_home,
            "latitude": None,
            "longitude": None,
            "cover_photo_url": None,
            **stats
        }
        nearby_list.append(cabin_dict)

    return nearby_list
