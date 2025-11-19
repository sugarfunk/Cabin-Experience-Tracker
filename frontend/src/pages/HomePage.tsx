import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { analyticsApi, tripsApi, cabinsApi } from '../services/api'
import Layout from '../components/Layout'

export default function HomePage() {
  const { data: stats } = useQuery({
    queryKey: ['analytics', 'stats'],
    queryFn: analyticsApi.getStats,
  })

  const { data: upcomingTrips } = useQuery({
    queryKey: ['trips', 'upcoming'],
    queryFn: () => tripsApi.getUpcoming(3),
  })

  const { data: recentCabins } = useQuery({
    queryKey: ['cabins', 'recent'],
    queryFn: () => cabinsApi.getAll({ limit: 3, sort_by: 'created_at', sort_order: 'desc' }),
  })

  const formatDate = (dateString?: string) => {
    if (!dateString) return 'TBD'
    return new Date(dateString).toLocaleDateString('en-US', {
      month: 'short',
      day: 'numeric',
    })
  }

  return (
    <Layout>
      <div>
        {/* Hero Section */}
        <div className="bg-gradient-to-r from-green-600 to-green-800 rounded-lg shadow-lg p-8 mb-8 text-white">
          <h1 className="text-4xl font-bold mb-2">Welcome to Your Cabin Adventures</h1>
          <p className="text-lg text-green-100">
            Track your mountain getaways, plan future trips, and relive your best memories
          </p>
        </div>

        {/* Quick Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-3xl font-bold text-green-600">
              {stats?.total_cabins || 0}
            </div>
            <div className="text-sm text-gray-600 mt-1">Cabins Tracked</div>
            <Link to="/cabins" className="text-xs text-green-600 hover:underline mt-2 inline-block">
              View all →
            </Link>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-3xl font-bold text-blue-600">
              {stats?.total_trips || 0}
            </div>
            <div className="text-sm text-gray-600 mt-1">Trips Completed</div>
            <Link to="/trips" className="text-xs text-blue-600 hover:underline mt-2 inline-block">
              View all →
            </Link>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-3xl font-bold text-purple-600">
              {stats?.total_nights || 0}
            </div>
            <div className="text-sm text-gray-600 mt-1">Nights in Cabins</div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <div className="text-3xl font-bold text-yellow-500">
              {stats?.average_rating ? `${stats.average_rating.toFixed(1)}★` : 'N/A'}
            </div>
            <div className="text-sm text-gray-600 mt-1">Average Rating</div>
            <Link to="/analytics" className="text-xs text-yellow-600 hover:underline mt-2 inline-block">
              View insights →
            </Link>
          </div>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          {/* Upcoming Trips */}
          <div className="bg-white rounded-lg shadow">
            <div className="p-6 border-b border-gray-200 flex items-center justify-between">
              <h2 className="text-xl font-semibold text-gray-900">Upcoming Trips</h2>
              <Link to="/trips" className="text-sm text-green-600 hover:underline">
                View all
              </Link>
            </div>
            <div className="p-6">
              {upcomingTrips && upcomingTrips.length > 0 ? (
                <div className="space-y-4">
                  {upcomingTrips.map((trip: any) => (
                    <Link
                      key={trip.id}
                      to={`/trips/${trip.id}`}
                      className="block border-l-4 border-green-500 pl-4 py-2 hover:bg-gray-50 transition"
                    >
                      <div className="font-medium text-gray-900">
                        {trip.name || `Trip #${trip.id}`}
                      </div>
                      <div className="text-sm text-gray-600">
                        {formatDate(trip.planned_checkin)} - {formatDate(trip.planned_checkout)}
                      </div>
                      <span className="inline-block mt-1 px-2 py-1 bg-green-100 text-green-800 text-xs rounded">
                        {trip.status}
                      </span>
                    </Link>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8">
                  <p className="text-gray-500 mb-3">No upcoming trips planned</p>
                  <Link
                    to="/trips/new"
                    className="inline-flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 text-sm"
                  >
                    + Plan a Trip
                  </Link>
                </div>
              )}
            </div>
          </div>

          {/* Recently Added Cabins */}
          <div className="bg-white rounded-lg shadow">
            <div className="p-6 border-b border-gray-200 flex items-center justify-between">
              <h2 className="text-xl font-semibold text-gray-900">Recently Added</h2>
              <Link to="/cabins" className="text-sm text-green-600 hover:underline">
                View all
              </Link>
            </div>
            <div className="p-6">
              {recentCabins?.cabins && recentCabins.cabins.length > 0 ? (
                <div className="space-y-4">
                  {recentCabins.cabins.map((cabin: any) => (
                    <Link
                      key={cabin.id}
                      to={`/cabins/${cabin.id}`}
                      className="block border-l-4 border-blue-500 pl-4 py-2 hover:bg-gray-50 transition"
                    >
                      <div className="font-medium text-gray-900">{cabin.name}</div>
                      {cabin.nickname && (
                        <div className="text-sm text-gray-600 italic">"{cabin.nickname}"</div>
                      )}
                      <div className="text-sm text-gray-500 mt-1">
                        {cabin.zone || cabin.state || 'Unknown location'}
                        {cabin.average_rating && (
                          <span className="ml-2 text-yellow-500">
                            ★ {cabin.average_rating.toFixed(1)}
                          </span>
                        )}
                      </div>
                    </Link>
                  ))}
                </div>
              ) : (
                <div className="text-center py-8">
                  <p className="text-gray-500 mb-3">No cabins tracked yet</p>
                  <Link
                    to="/cabins/new"
                    className="inline-flex items-center px-4 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 text-sm"
                  >
                    + Add Your First Cabin
                  </Link>
                </div>
              )}
            </div>
          </div>
        </div>

        {/* Quick Actions */}
        <div className="mt-8 grid grid-cols-1 md:grid-cols-3 gap-6">
          <Link
            to="/cabins/new"
            className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition text-center"
          >
            <div className="text-4xl mb-2">🏔️</div>
            <h3 className="text-lg font-semibold mb-1">Add a Cabin</h3>
            <p className="text-sm text-gray-600">Track a new mountain retreat</p>
          </Link>

          <Link
            to="/trips/new"
            className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition text-center"
          >
            <div className="text-4xl mb-2">🗺️</div>
            <h3 className="text-lg font-semibold mb-1">Plan a Trip</h3>
            <p className="text-sm text-gray-600">Organize your next adventure</p>
          </Link>

          <Link
            to="/analytics"
            className="bg-white p-6 rounded-lg shadow hover:shadow-lg transition text-center"
          >
            <div className="text-4xl mb-2">📊</div>
            <h3 className="text-lg font-semibold mb-1">View Analytics</h3>
            <p className="text-sm text-gray-600">Explore your cabin insights</p>
          </Link>
        </div>
      </div>
    </Layout>
  )
}
