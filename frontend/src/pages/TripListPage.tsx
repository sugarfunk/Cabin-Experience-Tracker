import { useState } from 'react'
import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { tripsApi } from '../services/api'
import type { Trip } from '../types'
import Layout from '../components/Layout'

export default function TripListPage() {
  const [status, setStatus] = useState<string>('')

  const { data, isLoading, error } = useQuery({
    queryKey: ['trips', { status }],
    queryFn: () =>
      tripsApi.getAll({
        status: status || undefined,
      }),
  })

  const trips: Trip[] = data?.trips || []
  const total = data?.total || 0

  const getStatusBadge = (tripStatus: string) => {
    const colors = {
      wishlist: 'bg-gray-100 text-gray-800',
      researching: 'bg-blue-100 text-blue-800',
      planning: 'bg-yellow-100 text-yellow-800',
      booked: 'bg-green-100 text-green-800',
      completed: 'bg-purple-100 text-purple-800',
      cancelled: 'bg-red-100 text-red-800',
    }
    return colors[tripStatus as keyof typeof colors] || 'bg-gray-100 text-gray-800'
  }

  const formatDate = (dateString?: string) => {
    if (!dateString) return 'Not set'
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
      year: 'numeric',
    })
  }

  return (
    <Layout>
      <div>
        <div className="sm:flex sm:items-center sm:justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Trips</h1>
            <p className="mt-2 text-sm text-gray-700">
              {total} {total === 1 ? 'trip' : 'trips'} tracked
            </p>
          </div>
          <div className="mt-4 sm:mt-0">
            <Link
              to="/trips/new"
              className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-green-600 hover:bg-green-700"
            >
              + Plan Trip
            </Link>
          </div>
        </div>

        {/* Filters */}
        <div className="mt-6 bg-white p-4 rounded-lg shadow">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700">Status</label>
              <select
                value={status}
                onChange={(e) => setStatus(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring-green-500"
              >
                <option value="">All Trips</option>
                <option value="wishlist">Wishlist</option>
                <option value="researching">Researching</option>
                <option value="planning">Planning</option>
                <option value="booked">Booked</option>
                <option value="completed">Completed</option>
                <option value="cancelled">Cancelled</option>
              </select>
            </div>
          </div>
        </div>

        {/* Trip List */}
        {isLoading ? (
          <div className="mt-6 text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-green-600"></div>
            <p className="mt-4 text-gray-600">Loading trips...</p>
          </div>
        ) : error ? (
          <div className="mt-6 bg-red-50 border border-red-200 rounded-lg p-4">
            <p className="text-red-800">Error loading trips. Please try again.</p>
          </div>
        ) : trips.length === 0 ? (
          <div className="mt-6 text-center py-12 bg-white rounded-lg shadow">
            <p className="text-gray-600">
              No trips found. Plan your first cabin adventure!
            </p>
            <Link
              to="/trips/new"
              className="mt-4 inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-green-600 hover:bg-green-700"
            >
              + Plan Trip
            </Link>
          </div>
        ) : (
          <div className="mt-6 space-y-4">
            {trips.map((trip) => (
              <Link
                key={trip.id}
                to={`/trips/${trip.id}`}
                className="block bg-white rounded-lg shadow hover:shadow-lg transition-shadow p-6"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-3">
                      <h3 className="text-lg font-semibold text-gray-900">
                        {trip.name || `Trip #${trip.id}`}
                      </h3>
                      <span
                        className={`px-2 py-1 rounded-full text-xs font-medium ${getStatusBadge(
                          trip.status
                        )}`}
                      >
                        {trip.status}
                      </span>
                    </div>

                    <div className="mt-2 grid grid-cols-1 md:grid-cols-3 gap-4 text-sm text-gray-600">
                      <div>
                        <span className="font-medium">Check-in:</span>{' '}
                        {formatDate(trip.actual_checkin || trip.planned_checkin)}
                      </div>
                      <div>
                        <span className="font-medium">Check-out:</span>{' '}
                        {formatDate(trip.actual_checkout || trip.planned_checkout)}
                      </div>
                      {trip.estimated_cost && (
                        <div>
                          <span className="font-medium">Budget:</span> $
                          {trip.estimated_cost.toLocaleString()}
                        </div>
                      )}
                    </div>

                    <div className="mt-3 flex items-center gap-4 text-sm text-gray-500">
                      {trip.activity_count > 0 && (
                        <span>{trip.activity_count} activities</span>
                      )}
                      {trip.photo_count > 0 && <span>{trip.photo_count} photos</span>}
                    </div>

                    {trip.notes && (
                      <p className="mt-2 text-sm text-gray-600 line-clamp-2">{trip.notes}</p>
                    )}
                  </div>
                </div>
              </Link>
            ))}
          </div>
        )}
      </div>
    </Layout>
  )
}
