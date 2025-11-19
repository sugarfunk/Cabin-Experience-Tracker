/**
 * TypeScript type definitions for the Cabin Review System
 */

export interface Cabin {
  id: number
  name: string
  nickname?: string
  slug: string
  state?: string
  region?: string
  town?: string
  nearest_town?: string
  distance_to_town?: number
  mountain_range?: string
  zone?: string
  elevation?: number
  latitude?: number
  longitude?: number
  distance_from_home?: number
  driving_time_from_home?: number
  booking_platform?: string
  listing_url?: string
  external_id?: string
  bedrooms?: number
  bathrooms?: number
  max_occupancy?: number
  square_feet?: number
  pet_friendly: boolean
  accessibility_features: string[]
  amenities: string[]
  price_per_night_min?: number
  price_per_night_max?: number
  typical_cleaning_fee?: number
  description?: string
  owner_notes?: string
  active: boolean
  bookmarked: boolean
  wishlist: boolean
  created_at: string
  updated_at?: string
  photo_count: number
  review_count: number
  average_rating?: number
  cover_photo_url?: string
}

export interface CabinCreate {
  name: string
  nickname?: string
  state?: string
  region?: string
  town?: string
  zone?: string
  latitude?: number
  longitude?: number
  bedrooms?: number
  bathrooms?: number
  max_occupancy?: number
  pet_friendly?: boolean
  amenities?: string[]
  booking_platform?: string
  listing_url?: string
  description?: string
}

export interface Photo {
  id: number
  cabin_id: number
  trip_id?: number
  original_filename: string
  url_original: string
  url_large: string
  url_medium: string
  url_thumbnail: string
  file_size: number
  width: number
  height: number
  format: string
  exif_data?: Record<string, any>
  taken_at?: string
  category: string
  tags: string[]
  caption?: string
  description?: string
  display_order: number
  is_featured: boolean
  is_cover: boolean
  uploaded_at: string
  processed_at?: string
}

export interface Review {
  id: number
  cabin_id: number
  trip_id?: number
  checkin_date: string
  checkout_date: string
  season?: 'spring' | 'summer' | 'fall' | 'winter'
  weather?: string
  companions: string[]
  trip_purpose: string[]
  overall_rating: number
  would_return: 'yes' | 'no' | 'maybe'
  would_recommend: boolean
  title?: string
  summary?: string
  detailed_review?: string
  pros: string[]
  cons: string[]
  memorable_moments?: string
  things_to_know?: string
  what_to_bring?: string
  best_time_to_visit?: string
  local_tips?: string
  improvements_needed?: string
  why_return_or_not?: string
  best_season_for_return?: 'spring' | 'summer' | 'fall' | 'winter'
  what_would_make_us_return?: string
  price_per_night?: number
  cleaning_fee?: number
  other_fees?: number
  total_cost?: number
  nights_stayed?: number
  is_public: boolean
  featured: boolean
  created_at: string
  updated_at?: string
  published_at?: string
  ratings: Rating[]
}

export interface Rating {
  id: number
  review_id: number
  category: string
  score: number
  notes?: string
}

export interface RatingCategory {
  value: string
  label: string
  description: string
}

export interface Trip {
  id: number
  cabin_id: number
  name?: string
  planned_checkin?: string
  planned_checkout?: string
  actual_checkin?: string
  actual_checkout?: string
  status: 'wishlist' | 'researching' | 'planning' | 'booked' | 'completed' | 'cancelled'
  estimated_cost?: number
  actual_cost?: number
  budget_notes?: string
  itinerary?: any
  packing_list?: any
  notes?: string
  booking_confirmation?: string
  booking_platform?: string
  booking_url?: string
  companions?: any
  created_at: string
  updated_at?: string
  activity_count: number
  photo_count: number
}

export interface Activity {
  id: number
  trip_id: number
  activity_type: string
  name: string
  date?: string
  rating?: number
  location?: string
  address?: string
  distance?: number
  elevation_gain?: number
  duration?: number
  difficulty?: 'easy' | 'moderate' | 'hard' | 'strenuous'
  notes?: string
  would_recommend: boolean
  would_repeat: boolean
  external_url?: string
  metadata?: Record<string, any>
}

export interface Analytics {
  stats: {
    total_cabins: number
    total_trips: number
    total_nights: number
    total_spent: number
    average_rating: number
    most_visited_zones: Array<{ zone: string; count: number }>
    favorite_season?: string
    by_season: Record<string, number>
  }
  insights: {
    best_overall: Array<{ cabin_id: number; cabin_name: string; avg_rating: number }>
    best_value: Array<{
      cabin_id: number
      cabin_name: string
      avg_rating: number
      avg_price: number
      value_score: number
    }>
    most_photographed: Array<{ cabin_id: number; cabin_name: string; photo_count: number }>
    most_reviewed: Array<{ cabin_id: number; cabin_name: string; review_count: number }>
  }
  trends: {
    trips_by_month: Array<{ month: string; count: number }>
    spending_by_month: Array<{ month: string; total: number }>
    ratings_by_month: Array<{ month: string; avg_rating: number }>
  }
  activities: {
    total_activities: number
    by_type: Record<string, number>
    total_hiking_miles: number
    total_running_miles: number
    top_rated: Array<{
      name: string
      type: string
      avg_rating: number
      times_done: number
    }>
  }
}

export interface PaginatedResponse<T> {
  items: T[]
  total: number
  skip: number
  limit: number
}
