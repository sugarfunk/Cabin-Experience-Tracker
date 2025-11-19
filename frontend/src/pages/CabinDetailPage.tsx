import { useParams, Link, useNavigate } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { cabinsApi, reviewsApi, tripsApi, photosApi } from '../services/api'
import Layout from '../components/Layout'
import toast from 'react-hot-toast'

export default function CabinDetailPage() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const cabinId = parseInt(id || '0')

  const { data: cabin, isLoading } = useQuery({
    queryKey: ['cabin', cabinId],
    queryFn: () => cabinsApi.getById(cabinId),
    enabled: !!cabinId,
  })

  const { data: reviewsData } = useQuery({
    queryKey: ['reviews', cabinId],
    queryFn: () => reviewsApi.getAll(cabinId),
    enabled: !!cabinId,
  })

  const { data: tripsData } = useQuery({
    queryKey: ['trips', cabinId],
    queryFn: () => tripsApi.getAll({ cabin_id: cabinId }),
    enabled: !!cabinId,
  })

  const { data: photos } = useQuery({
    queryKey: ['photos', cabinId],
    queryFn: () => photosApi.getCabinPhotos(cabinId),
    enabled: !!cabinId,
  })

  const deleteMutation = useMutation({
    mutationFn: () => cabinsApi.delete(cabinId),
    onSuccess: () => {
      toast.success('Cabin deleted successfully')
      navigate('/cabins')
    },
    onError: () => {
      toast.error('Failed to delete cabin')
    },
  })

  const toggleBookmarkMutation = useMutation({
    mutationFn: () =>
      cabinsApi.update(cabinId, { bookmarked: !cabin?.bookmarked }),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['cabin', cabinId] })
      toast.success(cabin?.bookmarked ? 'Removed from favorites' : 'Added to favorites')
    },
  })

  if (isLoading) {
    return (
      <Layout>
        <div className="text-center py-12">
          <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-green-600"></div>
        </div>
      </Layout>
    )
  }

  if (!cabin) {
    return (
      <Layout>
        <div className="text-center py-12">
          <p className="text-gray-600">Cabin not found</p>
          <Link to="/cabins" className="text-green-600 hover:text-green-700 mt-4 inline-block">
            Back to cabins
          </Link>
        </div>
      </Layout>
    )
  }

  const reviews = reviewsData?.reviews || []
  const trips = tripsData?.trips || []

  return (
    <Layout>
      <div>
        {/* Header */}
        <div className="mb-6">
          <div className="flex items-center justify-between">
            <div>
              <Link to="/cabins" className="text-green-600 hover:text-green-700 text-sm mb-2 inline-block">
                ← Back to cabins
              </Link>
              <h1 className="text-3xl font-bold text-gray-900">{cabin.name}</h1>
              {cabin.nickname && (
                <p className="text-lg text-gray-600 italic mt-1">"{cabin.nickname}"</p>
              )}
            </div>
            <div className="flex gap-2">
              <button
                onClick={() => toggleBookmarkMutation.mutate()}
                className={`px-4 py-2 rounded-md font-medium ${
                  cabin.bookmarked
                    ? 'bg-yellow-100 text-yellow-800 hover:bg-yellow-200'
                    : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                }`}
              >
                {cabin.bookmarked ? '⭐ Favorited' : '☆ Add to Favorites'}
              </button>
              <Link
                to={`/cabins/${cabin.id}/edit`}
                className="px-4 py-2 bg-blue-600 text-white rounded-md hover:bg-blue-700"
              >
                Edit
              </Link>
              <button
                onClick={() => {
                  if (confirm('Are you sure you want to delete this cabin?')) {
                    deleteMutation.mutate()
                  }
                }}
                className="px-4 py-2 bg-red-600 text-white rounded-md hover:bg-red-700"
              >
                Delete
              </button>
            </div>
          </div>
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Photos and Details */}
          <div className="lg:col-span-2 space-y-6">
            {/* Photo Gallery */}
            <div className="bg-white rounded-lg shadow overflow-hidden">
              {photos && photos.length > 0 ? (
                <div className="h-96 bg-gray-200">
                  <img
                    src={photos[0].url_large}
                    alt={cabin.name}
                    className="w-full h-full object-cover"
                  />
                </div>
              ) : (
                <div className="h-96 bg-gray-200 flex items-center justify-center">
                  <span className="text-gray-400 text-6xl">🏔️</span>
                </div>
              )}
              {photos && photos.length > 1 && (
                <div className="p-4 grid grid-cols-6 gap-2">
                  {photos.slice(1, 7).map((photo) => (
                    <img
                      key={photo.id}
                      src={photo.url_thumbnail}
                      alt=""
                      className="w-full h-20 object-cover rounded cursor-pointer hover:opacity-75"
                    />
                  ))}
                </div>
              )}
            </div>

            {/* Description */}
            {cabin.description && (
              <div className="bg-white rounded-lg shadow p-6">
                <h2 className="text-xl font-semibold mb-3">Description</h2>
                <p className="text-gray-700 whitespace-pre-line">{cabin.description}</p>
              </div>
            )}

            {/* Reviews */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-semibold">Reviews ({reviews.length})</h2>
                <Link
                  to={`/cabins/${cabin.id}/review/new`}
                  className="text-green-600 hover:text-green-700 font-medium"
                >
                  + Write Review
                </Link>
              </div>
              {reviews.length === 0 ? (
                <p className="text-gray-600">No reviews yet. Be the first to review!</p>
              ) : (
                <div className="space-y-4">
                  {reviews.slice(0, 3).map((review: any) => (
                    <div key={review.id} className="border-b pb-4 last:border-0">
                      <div className="flex items-center justify-between">
                        <div className="flex items-center gap-2">
                          <span className="text-yellow-500">★</span>
                          <span className="font-semibold">{review.overall_rating.toFixed(1)}</span>
                          {review.title && <span className="text-gray-700">• {review.title}</span>}
                        </div>
                        <span className="text-sm text-gray-500">
                          {new Date(review.checkin_date).toLocaleDateString()}
                        </span>
                      </div>
                      {review.summary && (
                        <p className="mt-2 text-gray-700 text-sm">{review.summary}</p>
                      )}
                    </div>
                  ))}
                </div>
              )}
            </div>

            {/* Trips */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-semibold">Trips ({trips.length})</h2>
                <Link
                  to={`/trips/new?cabin=${cabin.id}`}
                  className="text-green-600 hover:text-green-700 font-medium"
                >
                  + Plan Trip
                </Link>
              </div>
              {trips.length === 0 ? (
                <p className="text-gray-600">No trips planned yet.</p>
              ) : (
                <div className="space-y-3">
                  {trips.slice(0, 5).map((trip: any) => (
                    <Link
                      key={trip.id}
                      to={`/trips/${trip.id}`}
                      className="block p-3 bg-gray-50 rounded hover:bg-gray-100"
                    >
                      <div className="flex items-center justify-between">
                        <span className="font-medium">{trip.name || 'Untitled Trip'}</span>
                        <span className="text-sm px-2 py-1 bg-green-100 text-green-800 rounded">
                          {trip.status}
                        </span>
                      </div>
                      {trip.planned_checkin && (
                        <span className="text-sm text-gray-600">
                          {new Date(trip.planned_checkin).toLocaleDateString()}
                        </span>
                      )}
                    </Link>
                  ))}
                </div>
              )}
            </div>
          </div>

          {/* Right Column - Info */}
          <div className="space-y-6">
            {/* Quick Stats */}
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="font-semibold mb-4">Quick Info</h3>
              <dl className="space-y-3">
                {cabin.zone && (
                  <div>
                    <dt className="text-sm text-gray-600">Zone</dt>
                    <dd className="text-gray-900">{cabin.zone}</dd>
                  </div>
                )}
                {cabin.state && (
                  <div>
                    <dt className="text-sm text-gray-600">Location</dt>
                    <dd className="text-gray-900">{cabin.state}</dd>
                  </div>
                )}
                {cabin.bedrooms && (
                  <div>
                    <dt className="text-sm text-gray-600">Bedrooms</dt>
                    <dd className="text-gray-900">{cabin.bedrooms}</dd>
                  </div>
                )}
                {cabin.bathrooms && (
                  <div>
                    <dt className="text-sm text-gray-600">Bathrooms</dt>
                    <dd className="text-gray-900">{cabin.bathrooms}</dd>
                  </div>
                )}
                {cabin.max_occupancy && (
                  <div>
                    <dt className="text-sm text-gray-600">Max Occupancy</dt>
                    <dd className="text-gray-900">{cabin.max_occupancy} guests</dd>
                  </div>
                )}
                <div>
                  <dt className="text-sm text-gray-600">Pet Friendly</dt>
                  <dd className="text-gray-900">{cabin.pet_friendly ? 'Yes 🐾' : 'No'}</dd>
                </div>
              </dl>
            </div>

            {/* Amenities */}
            {cabin.amenities && cabin.amenities.length > 0 && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="font-semibold mb-4">Amenities</h3>
                <div className="flex flex-wrap gap-2">
                  {cabin.amenities.map((amenity) => (
                    <span
                      key={amenity}
                      className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm"
                    >
                      {amenity.replace('_', ' ')}
                    </span>
                  ))}
                </div>
              </div>
            )}

            {/* Pricing */}
            {(cabin.price_per_night_min || cabin.price_per_night_max) && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="font-semibold mb-4">Pricing</h3>
                <div className="space-y-2">
                  {cabin.price_per_night_min && cabin.price_per_night_max && (
                    <div>
                      <span className="text-sm text-gray-600">Per Night</span>
                      <div className="text-gray-900">
                        ${cabin.price_per_night_min} - ${cabin.price_per_night_max}
                      </div>
                    </div>
                  )}
                  {cabin.typical_cleaning_fee && (
                    <div>
                      <span className="text-sm text-gray-600">Cleaning Fee</span>
                      <div className="text-gray-900">${cabin.typical_cleaning_fee}</div>
                    </div>
                  )}
                </div>
              </div>
            )}

            {/* Booking */}
            {cabin.listing_url && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="font-semibold mb-4">Booking</h3>
                <a
                  href={cabin.listing_url}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="block w-full text-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700"
                >
                  View on {cabin.booking_platform || 'Listing Site'} →
                </a>
              </div>
            )}
          </div>
        </div>
      </div>
    </Layout>
  )
}
