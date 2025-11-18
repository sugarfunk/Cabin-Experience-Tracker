import { Link } from 'react-router-dom'

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50">
      <div className="container mx-auto px-4 py-16">
        <div className="text-center">
          <h1 className="text-5xl font-bold text-gray-900 mb-4">
            Mountain Cabin Review System
          </h1>
          <p className="text-xl text-gray-600 mb-8">
            Track, rate, and plan your perfect mountain cabin getaways
          </p>
          <div className="flex gap-4 justify-center">
            <Link
              to="/cabins"
              className="px-6 py-3 bg-green-600 text-white rounded-lg hover:bg-green-700 transition"
            >
              Browse Cabins
            </Link>
            <a
              href="http://localhost:8000/api/docs"
              target="_blank"
              rel="noopener noreferrer"
              className="px-6 py-3 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition"
            >
              API Documentation
            </a>
          </div>
        </div>

        <div className="mt-16 grid md:grid-cols-3 gap-8">
          <div className="bg-white p-6 rounded-lg shadow-md">
            <h3 className="text-xl font-semibold mb-2">Track Experiences</h3>
            <p className="text-gray-600">
              Comprehensive tracking with detailed ratings, photos, and reviews
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <h3 className="text-xl font-semibold mb-2">Plan Trips</h3>
            <p className="text-gray-600">
              Organize future getaways with itineraries and packing lists
            </p>
          </div>
          <div className="bg-white p-6 rounded-lg shadow-md">
            <h3 className="text-xl font-semibold mb-2">AI-Powered Insights</h3>
            <p className="text-gray-600">
              Get personalized recommendations and trip summaries
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
