import { useQuery } from '@tanstack/react-query'
import { analyticsApi } from '../services/api'
import Layout from '../components/Layout'

export default function AnalyticsPage() {
  const { data: stats } = useQuery({
    queryKey: ['analytics', 'stats'],
    queryFn: analyticsApi.getStats,
  })

  const { data: insights } = useQuery({
    queryKey: ['analytics', 'insights'],
    queryFn: analyticsApi.getInsights,
  })

  const { data: activities } = useQuery({
    queryKey: ['analytics', 'activities'],
    queryFn: analyticsApi.getActivities,
  })

  return (
    <Layout>
      <div>
        <h1 className="text-3xl font-bold text-gray-900 mb-6">Analytics & Insights</h1>

        {/* Personal Stats */}
        <div className="mb-8">
          <h2 className="text-xl font-semibold mb-4">Your Cabin Adventures</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-green-600">
                {stats?.total_cabins || 0}
              </div>
              <div className="text-sm text-gray-600 mt-1">Cabins Tracked</div>
            </div>

            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-blue-600">
                {stats?.total_trips || 0}
              </div>
              <div className="text-sm text-gray-600 mt-1">Trips Completed</div>
            </div>

            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-purple-600">
                {stats?.total_nights || 0}
              </div>
              <div className="text-sm text-gray-600 mt-1">Nights in Cabins</div>
            </div>

            <div className="bg-white rounded-lg shadow p-6">
              <div className="text-3xl font-bold text-orange-600">
                ${stats?.total_spent?.toLocaleString() || 0}
              </div>
              <div className="text-sm text-gray-600 mt-1">Total Spent</div>
            </div>
          </div>
        </div>

        {/* Average Rating & Zones */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-4">Average Rating</h3>
            <div className="flex items-center gap-3">
              <span className="text-5xl font-bold text-yellow-500">
                {stats?.average_rating?.toFixed(1) || '0.0'}
              </span>
              <span className="text-4xl text-yellow-500">★</span>
            </div>
          </div>

          <div className="bg-white rounded-lg shadow p-6">
            <h3 className="text-lg font-semibold mb-4">Most Visited Zones</h3>
            <div className="space-y-2">
              {stats?.most_visited_zones?.map((zone: any) => (
                <div key={zone.zone} className="flex items-center justify-between">
                  <span className="text-gray-700">{zone.zone}</span>
                  <span className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm font-medium">
                    {zone.count} trips
                  </span>
                </div>
              ))}
              {(!stats?.most_visited_zones || stats.most_visited_zones.length === 0) && (
                <p className="text-gray-500 text-sm">No trip data yet</p>
              )}
            </div>
          </div>
        </div>

        {/* Best Cabins */}
        {insights?.best_overall && insights.best_overall.length > 0 && (
          <div className="mb-8">
            <h2 className="text-xl font-semibold mb-4">Top Rated Cabins</h2>
            <div className="bg-white rounded-lg shadow overflow-hidden">
              <table className="min-w-full divide-y divide-gray-200">
                <thead className="bg-gray-50">
                  <tr>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Cabin
                    </th>
                    <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">
                      Rating
                    </th>
                  </tr>
                </thead>
                <tbody className="bg-white divide-y divide-gray-200">
                  {insights.best_overall.slice(0, 5).map((cabin: any) => (
                    <tr key={cabin.cabin_id}>
                      <td className="px-6 py-4 whitespace-nowrap text-sm text-gray-900">
                        {cabin.cabin_name}
                      </td>
                      <td className="px-6 py-4 whitespace-nowrap">
                        <span className="text-yellow-500">★ {cabin.avg_rating.toFixed(1)}</span>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        )}

        {/* Activity Stats */}
        {activities && activities.total_activities > 0 && (
          <div className="mb-8">
            <h2 className="text-xl font-semibold mb-4">Activity Statistics</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div className="bg-white rounded-lg shadow p-6">
                <div className="text-2xl font-bold text-green-600">
                  {activities.total_hiking_miles?.toFixed(1) || 0}
                </div>
                <div className="text-sm text-gray-600 mt-1">Miles Hiked</div>
              </div>

              <div className="bg-white rounded-lg shadow p-6">
                <div className="text-2xl font-bold text-blue-600">
                  {activities.total_running_miles?.toFixed(1) || 0}
                </div>
                <div className="text-sm text-gray-600 mt-1">Miles Run</div>
              </div>

              <div className="bg-white rounded-lg shadow p-6">
                <div className="text-2xl font-bold text-purple-600">
                  {activities.total_activities || 0}
                </div>
                <div className="text-sm text-gray-600 mt-1">Total Activities</div>
              </div>
            </div>
          </div>
        )}

        {/* Empty State */}
        {stats?.total_cabins === 0 && (
          <div className="bg-white rounded-lg shadow p-12 text-center">
            <p className="text-gray-600 mb-4">
              No data yet. Start tracking your cabin adventures!
            </p>
            <a
              href="/cabins/new"
              className="inline-block px-6 py-3 bg-green-600 text-white rounded-md hover:bg-green-700"
            >
              Add Your First Cabin
            </a>
          </div>
        )}
      </div>
    </Layout>
  )
}
