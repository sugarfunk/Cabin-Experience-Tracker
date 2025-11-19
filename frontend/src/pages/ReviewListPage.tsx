import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { reviewsApi, cabinsApi } from '../services/api'
import Layout from '../components/Layout'

export default function ReviewListPage() {
  const { data, isLoading, error } = useQuery({
    queryKey: ['reviews'],
    queryFn: () => reviewsApi.getAll(),
  })

  const reviews = data?.reviews || []
  const total = data?.total || 0

  const formatDate = (dateString: string) => {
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
            <h1 className="text-3xl font-bold text-gray-900">Reviews</h1>
            <p className="mt-2 text-sm text-gray-700">
              {total} {total === 1 ? 'review' : 'reviews'} written
            </p>
          </div>
        </div>

        {/* Review List */}
        {isLoading ? (
          <div className="mt-6 text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-green-600"></div>
            <p className="mt-4 text-gray-600">Loading reviews...</p>
          </div>
        ) : error ? (
          <div className="mt-6 bg-red-50 border border-red-200 rounded-lg p-4">
            <p className="text-red-800">Error loading reviews. Please try again.</p>
          </div>
        ) : reviews.length === 0 ? (
          <div className="mt-6 text-center py-12 bg-white rounded-lg shadow">
            <p className="text-gray-600">
              No reviews yet. Visit a cabin and write your first review!
            </p>
          </div>
        ) : (
          <div className="mt-6 space-y-4">
            {reviews.map((review: any) => (
              <div
                key={review.id}
                className="bg-white rounded-lg shadow hover:shadow-lg transition-shadow p-6"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-3">
                      <Link
                        to={`/cabins/${review.cabin_id}`}
                        className="text-lg font-semibold text-gray-900 hover:text-green-600"
                      >
                        {review.cabin_name || `Cabin #${review.cabin_id}`}
                      </Link>
                      <span className="text-yellow-500 font-medium">
                        ★ {review.overall_rating}/5
                      </span>
                    </div>

                    {review.title && (
                      <h3 className="mt-2 text-md font-medium text-gray-800">{review.title}</h3>
                    )}

                    {review.summary && (
                      <p className="mt-2 text-gray-700 line-clamp-2">{review.summary}</p>
                    )}

                    <div className="mt-3 flex items-center gap-4 text-sm text-gray-600">
                      <span>
                        {formatDate(review.checkin_date)} - {formatDate(review.checkout_date)}
                      </span>
                      {review.season && <span className="capitalize">{review.season}</span>}
                      {review.nights_stayed && <span>{review.nights_stayed} nights</span>}
                    </div>

                    {review.pros && review.pros.length > 0 && (
                      <div className="mt-3 flex flex-wrap gap-2">
                        {review.pros.slice(0, 3).map((pro: string, idx: number) => (
                          <span
                            key={idx}
                            className="px-2 py-1 bg-green-100 text-green-800 text-xs rounded"
                          >
                            ✓ {pro}
                          </span>
                        ))}
                      </div>
                    )}
                  </div>

                  <div className="ml-4 text-right">
                    <div className="text-sm text-gray-500">
                      {formatDate(review.created_at)}
                    </div>
                    {review.would_recommend && (
                      <div className="mt-2 text-xs text-green-600 font-medium">
                        Would Recommend
                      </div>
                    )}
                  </div>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </Layout>
  )
}
