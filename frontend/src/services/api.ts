/**
 * API client for the Cabin Review System backend
 */
import axios from 'axios'
import type { Cabin, CabinCreate, Photo, Review, Trip, Activity, Analytics, RatingCategory } from '../types'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Cabins API
export const cabinsApi = {
  getAll: async (params?: {
    search?: string
    zone?: string
    state?: string
    min_bedrooms?: number
    pet_friendly?: boolean
    bookmarked?: boolean
    wishlist?: boolean
    skip?: number
    limit?: number
    sort_by?: string
    sort_order?: string
  }) => {
    const response = await api.get('/api/v1/cabins', { params })
    return response.data
  },

  getById: async (id: number) => {
    const response = await api.get<Cabin>(`/api/v1/cabins/${id}`)
    return response.data
  },

  getBySlug: async (slug: string) => {
    const response = await api.get<Cabin>(`/api/v1/cabins/slug/${slug}`)
    return response.data
  },

  create: async (data: CabinCreate) => {
    const response = await api.post<Cabin>('/api/v1/cabins', data)
    return response.data
  },

  update: async (id: number, data: Partial<CabinCreate>) => {
    const response = await api.put<Cabin>(`/api/v1/cabins/${id}`, data)
    return response.data
  },

  delete: async (id: number) => {
    await api.delete(`/api/v1/cabins/${id}`)
  },

  getNearby: async (id: number, limit = 5) => {
    const response = await api.get(`/api/v1/cabins/${id}/nearby`, { params: { limit } })
    return response.data
  },
}

// Photos API
export const photosApi = {
  upload: async (cabinId: number, file: File, options?: {
    category?: string
    caption?: string
    tags?: string[]
    tripId?: number
  }) => {
    const formData = new FormData()
    formData.append('cabin_id', cabinId.toString())
    formData.append('file', file)
    if (options?.category) formData.append('category', options.category)
    if (options?.caption) formData.append('caption', options.caption)
    if (options?.tags) formData.append('tags', options.tags.join(','))
    if (options?.tripId) formData.append('trip_id', options.tripId.toString())

    const response = await api.post<Photo>('/api/v1/photos/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    })
    return response.data
  },

  getCabinPhotos: async (cabinId: number, category?: string) => {
    const response = await api.get<Photo[]>(`/api/v1/photos/cabin/${cabinId}`, {
      params: { category },
    })
    return response.data
  },

  getById: async (id: number) => {
    const response = await api.get<Photo>(`/api/v1/photos/${id}`)
    return response.data
  },

  update: async (id: number, data: Partial<Photo>) => {
    const response = await api.put<Photo>(`/api/v1/photos/${id}`, data)
    return response.data
  },

  delete: async (id: number) => {
    await api.delete(`/api/v1/photos/${id}`)
  },

  getCover: async (cabinId: number) => {
    const response = await api.get<Photo>(`/api/v1/photos/cabin/${cabinId}/cover`)
    return response.data
  },

  getFeatured: async (cabinId: number) => {
    const response = await api.get<Photo[]>(`/api/v1/photos/cabin/${cabinId}/featured`)
    return response.data
  },

  reorder: async (photoOrders: Record<number, number>) => {
    await api.post('/api/v1/photos/reorder', { photo_orders: photoOrders })
  },
}

// Reviews API
export const reviewsApi = {
  getAll: async (cabinId?: number, skip = 0, limit = 20) => {
    const response = await api.get('/api/v1/reviews', {
      params: { cabin_id: cabinId, skip, limit },
    })
    return response.data
  },

  getById: async (id: number) => {
    const response = await api.get<Review>(`/api/v1/reviews/${id}`)
    return response.data
  },

  create: async (data: any) => {
    const response = await api.post<Review>('/api/v1/reviews', data)
    return response.data
  },

  update: async (id: number, data: Partial<Review>) => {
    const response = await api.put<Review>(`/api/v1/reviews/${id}`, data)
    return response.data
  },

  delete: async (id: number) => {
    await api.delete(`/api/v1/reviews/${id}`)
  },

  getStats: async (cabinId: number) => {
    const response = await api.get(`/api/v1/reviews/cabin/${cabinId}/stats`)
    return response.data
  },

  getRatingCategories: async () => {
    const response = await api.get<RatingCategory[]>('/api/v1/reviews/rating-categories')
    return response.data
  },
}

// Trips API
export const tripsApi = {
  getAll: async (params?: {
    cabin_id?: number
    status?: string
    skip?: number
    limit?: number
  }) => {
    const response = await api.get('/api/v1/trips', { params })
    return response.data
  },

  getUpcoming: async (limit = 10) => {
    const response = await api.get<Trip[]>('/api/v1/trips/upcoming', { params: { limit } })
    return response.data
  },

  getPast: async (limit = 10) => {
    const response = await api.get<Trip[]>('/api/v1/trips/past', { params: { limit } })
    return response.data
  },

  getById: async (id: number) => {
    const response = await api.get<Trip>(`/api/v1/trips/${id}`)
    return response.data
  },

  create: async (data: any) => {
    const response = await api.post<Trip>('/api/v1/trips', data)
    return response.data
  },

  update: async (id: number, data: Partial<Trip>) => {
    const response = await api.put<Trip>(`/api/v1/trips/${id}`, data)
    return response.data
  },

  delete: async (id: number) => {
    await api.delete(`/api/v1/trips/${id}`)
  },

  // Activities
  getActivities: async (tripId: number, activityType?: string) => {
    const response = await api.get<Activity[]>(`/api/v1/trips/${tripId}/activities`, {
      params: { activity_type: activityType },
    })
    return response.data
  },

  createActivity: async (tripId: number, data: any) => {
    const response = await api.post<Activity>(`/api/v1/trips/${tripId}/activities`, data)
    return response.data
  },

  updateActivity: async (activityId: number, data: Partial<Activity>) => {
    const response = await api.put<Activity>(`/api/v1/trips/activities/${activityId}`, data)
    return response.data
  },

  deleteActivity: async (activityId: number) => {
    await api.delete(`/api/v1/trips/activities/${activityId}`)
  },
}

// Analytics API
export const analyticsApi = {
  getStats: async () => {
    const response = await api.get('/api/v1/analytics/stats')
    return response.data
  },

  getInsights: async () => {
    const response = await api.get('/api/v1/analytics/insights')
    return response.data
  },

  getTrends: async (months = 12) => {
    const response = await api.get('/api/v1/analytics/trends', { params: { months } })
    return response.data
  },

  getActivities: async () => {
    const response = await api.get('/api/v1/analytics/activities')
    return response.data
  },
}

export default api
