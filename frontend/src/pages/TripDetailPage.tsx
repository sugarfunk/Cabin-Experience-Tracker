import { Link, useParams, useNavigate } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { tripsApi, cabinsApi } from '../services/api'
import Layout from '../components/Layout'
import toast from 'react-hot-toast'

export default function TripDetailPage() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const tripId = parseInt(id || '0')

  const { data: trip, isLoading } = useQuery({
    queryKey: ['trip', tripId],
    queryFn: () => tripsApi.getById(tripId),
    enabled: !!tripId,
  })

  const { data: cabin } = useQuery({
    queryKey: ['cabin', trip?.cabin_id],
    queryFn: () => cabinsApi.getById(trip!.cabin_id),
    enabled: !!trip?.cabin_id,
  })

  const { data: activities } = useQuery({
    queryKey: ['trip-activities', tripId],
    queryFn: () => tripsApi.getActivities(tripId),
    enabled: !!tripId,
  })

  const deleteMutation = useMutation({
    mutationFn: () => tripsApi.delete(tripId),
    onSuccess: () => {
      toast.success('Trip deleted successfully')
      queryClient.invalidateQueries({ queryKey: ['trips'] })
      navigate('/trips')
    },
    onError: () => {
      toast.error('Failed to delete trip')
    },
  })

  const handleDelete = () => {
    if (window.confirm('Are you sure you want to delete this trip?')) {
      deleteMutation.mutate()
    }
  }

  const formatDate = (dateString?: string) => {
    if (!dateString) return 'Not set'
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'long',
      day: 'numeric',
      year: 'numeric',
    })
  }

  const getStatusBadge = (status: string) => {
    const colors = {
      wishlist: 'bg-gray-100 text-gray-800',
      researching: 'bg-blue-100 text-blue-800',
      planning: 'bg-yellow-100 text-yellow-800',
      booked: 'bg-green-100 text-green-800',
      completed: 'bg-purple-100 text-purple-800',
      cancelled: 'bg-red-100 text-red-800',
    }
    return colors[status as keyof typeof colors] || 'bg-gray-100 text-gray-800'
  }

  if (isLoading) {
    return (
      <Layout>
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-green-600"></div>
          <p className="mt-4 text-gray-600">Loading trip...</p>
        </div>
      </Layout>
    )
  }

  if (!trip) {
    return (
      <Layout>
        <div className="text-center py-12">
          <p className="text-gray-600">Trip not found</p>
          <Link
            to="/trips"
            className="mt-4 inline-block text-green-600 hover:text-green-700"
          >
            Back to Trips
          </Link>
        </div>
      </Layout>
    )
  }

  return (
    <Layout>
      <div>
        {/* Header */}
        <div className="mb-6">
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                {trip.name || `Trip #${trip.id}`}
              </h1>
              {cabin && (
                <p className="mt-2 text-gray-600">
                  to{' '}
                  <Link to={`/cabins/${cabin.id}`} className="text-green-600 hover:underline">
                    {cabin.name}
                  </Link>
                </p>
              )}
            </div>
            <div className="flex items-center gap-3">
              <span className={`px-3 py-1 rounded-full text-sm font-medium ${getStatusBadge(trip.status)}`}>
                {trip.status}
              </span>
              <Link
                to={`/trips/${trip.id}/edit`}
                className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"
              >
                Edit
              </Link>
              <button
                onClick={handleDelete}
                className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700"
              >
                Delete
              </button>
            </div>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Main Content */}
          <div className="lg:col-span-2 space-y-6">
            {/* Trip Details */}
            <div className="bg-white rounded-lg shadow p-6">
              <h2 className="text-xl font-semibold mb-4">Trip Details</h2>
              <div className="grid grid-cols-2 gap-4 text-sm">
                <div>
                  <span className="font-medium text-gray-700">Planned Check-in:</span>
                  <p className="text-gray-900">{formatDate(trip.planned_checkin)}</p>
                </div>
                <div>
                  <span className="font-medium text-gray-700">Planned Check-out:</span>
                  <p className="text-gray-900">{formatDate(trip.planned_checkout)}</p>
                </div>
                {trip.actual_checkin && (
                  <div>
                    <span className="font-medium text-gray-700">Actual Check-in:</span>
                    <p className="text-gray-900">{formatDate(trip.actual_checkin)}</p>
                  </div>
                )}
                {trip.actual_checkout && (
                  <div>
                    <span className="font-medium text-gray-700">Actual Check-out:</span>
                    <p className="text-gray-900">{formatDate(trip.actual_checkout)}</p>
                  </div>
                )}
              </div>
            </div>

            {/* Notes */}
            {trip.notes && (
              <div className="bg-white rounded-lg shadow p-6">
                <h2 className="text-xl font-semibold mb-4">Notes</h2>
                <p className="text-gray-700 whitespace-pre-wrap">{trip.notes}</p>
              </div>
            )}

            {/* Activities */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-semibold">Activities</h2>
                <button className="text-sm text-green-600 hover:text-green-700">
                  + Add Activity
                </button>
              </div>
              {activities && activities.length > 0 ? (
                <div className="space-y-3">
                  {activities.map((activity: any) => (
                    <div key={activity.id} className="border-l-4 border-green-500 pl-4 py-2">
                      <div className="flex items-center justify-between">
                        <div>
                          <h3 className="font-medium text-gray-900">{activity.name}</h3>
                          <p className="text-sm text-gray-600">{activity.activity_type}</p>
                        </div>
                        {activity.rating && (
                          <span className="text-yellow-500">★ {activity.rating}</span>
                        )}
                      </div>
                      {activity.distance && (
                        <p className="text-sm text-gray-600 mt-1">
                          {activity.distance} miles
                          {activity.elevation_gain && ` • ${activity.elevation_gain}ft elevation gain`}
                        </p>
                      )}
                      {activity.notes && (
                        <p className="text-sm text-gray-700 mt-2">{activity.notes}</p>
                      )}
                    </div>
                  ))}
                </div>
              ) : (
                <p className="text-gray-500 text-sm">No activities logged yet</p>
              )}
            </div>
          </div>

          {/* Sidebar */}
          <div className="space-y-6">
            {/* Budget */}
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="text-lg font-semibold mb-4">Budget</h3>
              <div className="space-y-3">
                {trip.estimated_cost && (
                  <div className="flex justify-between">
                    <span className="text-gray-600">Estimated:</span>
                    <span className="font-medium">${trip.estimated_cost.toLocaleString()}</span>
                  </div>
                )}
                {trip.actual_cost && (
                  <div className="flex justify-between">
                    <span className="text-gray-600">Actual:</span>
                    <span className="font-medium">${trip.actual_cost.toLocaleString()}</span>
                  </div>
                )}
              </div>
              {trip.budget_notes && (
                <p className="mt-3 text-sm text-gray-600 pt-3 border-t">
                  {trip.budget_notes}
                </p>
              )}
            </div>

            {/* Booking Info */}
            {trip.booking_confirmation && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-semibold mb-4">Booking</h3>
                <div className="space-y-2 text-sm">
                  {trip.booking_platform && (
                    <div>
                      <span className="text-gray-600">Platform:</span>
                      <p className="font-medium">{trip.booking_platform}</p>
                    </div>
                  )}
                  <div>
                    <span className="text-gray-600">Confirmation:</span>
                    <p className="font-medium">{trip.booking_confirmation}</p>
                  </div>
                  {trip.booking_url && (
                    <a
                      href={trip.booking_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-block mt-2 text-green-600 hover:underline"
                    >
                      View Booking →
                    </a>
                  )}
                </div>
              </div>
            )}

            {/* Photos */}
            {trip.photo_count > 0 && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-semibold mb-2">Photos</h3>
                <p className="text-gray-600">{trip.photo_count} photos</p>
              </div>
            )}
          </div>
        </div>
      </div>
    </Layout>
  )
}
