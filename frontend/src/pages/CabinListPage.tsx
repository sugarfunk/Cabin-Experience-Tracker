import { useState } from 'react'
import { Link } from 'react-router-dom'
import { useQuery } from '@tanstack/react-query'
import { cabinsApi } from '../services/api'
import type { Cabin } from '../types'
import Layout from '../components/Layout'

export default function CabinListPage() {
  const [search, setSearch] = useState('')
  const [zone, setZone] = useState('')
  const [petFriendly, setPetFriendly] = useState<boolean | undefined>()
  const [bookmarked, setBookmarked] = useState<boolean | undefined>()
  const [sortBy, setSortBy] = useState('created_at')

  const { data, isLoading, error } = useQuery({
    queryKey: ['cabins', { search, zone, petFriendly, bookmarked, sortBy }],
    queryFn: () =>
      cabinsApi.getAll({
        search: search || undefined,
        zone: zone || undefined,
        pet_friendly: petFriendly,
        bookmarked,
        sort_by: sortBy,
        sort_order: 'desc',
      }),
  })

  const cabins: Cabin[] = data?.cabins || []
  const total = data?.total || 0

  return (
    <Layout>
      <div>
        <div className="sm:flex sm:items-center sm:justify-between">
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Mountain Cabins</h1>
            <p className="mt-2 text-sm text-gray-700">
              {total} {total === 1 ? 'cabin' : 'cabins'} tracked
            </p>
          </div>
          <div className="mt-4 sm:mt-0">
            <Link
              to="/cabins/new"
              className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-green-600 hover:bg-green-700"
            >
              + Add Cabin
            </Link>
          </div>
        </div>

        {/* Filters */}
        <div className="mt-6 bg-white p-4 rounded-lg shadow">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700">Search</label>
              <input
                type="text"
                value={search}
                onChange={(e) => setSearch(e.target.value)}
                placeholder="Search cabins..."
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring-green-500"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700">Zone</label>
              <select
                value={zone}
                onChange={(e) => setZone(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring-green-500"
              >
                <option value="">All Zones</option>
                <option value="Blue Ridge">Blue Ridge</option>
                <option value="Smokies">Smokies</option>
                <option value="Chattahoochee">Chattahoochee</option>
              </select>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700">Filter</label>
              <div className="mt-1 space-x-4">
                <label className="inline-flex items-center">
                  <input
                    type="checkbox"
                    checked={petFriendly === true}
                    onChange={(e) => setPetFriendly(e.target.checked ? true : undefined)}
                    className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                  />
                  <span className="ml-2 text-sm text-gray-700">Pet Friendly</span>
                </label>
                <label className="inline-flex items-center">
                  <input
                    type="checkbox"
                    checked={bookmarked === true}
                    onChange={(e) => setBookmarked(e.target.checked ? true : undefined)}
                    className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                  />
                  <span className="ml-2 text-sm text-gray-700">Favorites</span>
                </label>
              </div>
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-700">Sort By</label>
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value)}
                className="mt-1 block w-full rounded-md border-gray-300 shadow-sm focus:border-green-500 focus:ring-green-500"
              >
                <option value="created_at">Recently Added</option>
                <option value="name">Name</option>
                <option value="rating">Rating</option>
              </select>
            </div>
          </div>
        </div>

        {/* Cabin Grid */}
        {isLoading ? (
          <div className="mt-6 text-center py-12">
            <div className="inline-block animate-spin rounded-full h-12 w-12 border-b-2 border-green-600"></div>
            <p className="mt-4 text-gray-600">Loading cabins...</p>
          </div>
        ) : error ? (
          <div className="mt-6 bg-red-50 border border-red-200 rounded-lg p-4">
            <p className="text-red-800">Error loading cabins. Please try again.</p>
          </div>
        ) : cabins.length === 0 ? (
          <div className="mt-6 text-center py-12 bg-white rounded-lg shadow">
            <p className="text-gray-600">
              No cabins found. Add your first cabin to get started!
            </p>
            <Link
              to="/cabins/new"
              className="mt-4 inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-green-600 hover:bg-green-700"
            >
              + Add Cabin
            </Link>
          </div>
        ) : (
          <div className="mt-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {cabins.map((cabin) => (
              <Link
                key={cabin.id}
                to={`/cabins/${cabin.id}`}
                className="bg-white rounded-lg shadow hover:shadow-lg transition-shadow overflow-hidden"
              >
                <div className="h-48 bg-gray-200 flex items-center justify-center">
                  <span className="text-gray-400 text-4xl">🏔️</span>
                </div>
                <div className="p-4">
                  <h3 className="text-lg font-semibold text-gray-900">{cabin.name}</h3>
                  {cabin.nickname && (
                    <p className="text-sm text-gray-600 italic">"{cabin.nickname}"</p>
                  )}
                  <div className="mt-2 text-sm text-gray-600">
                    {cabin.zone || cabin.state || 'Unknown'}
                  </div>
                  <div className="mt-3 flex items-center justify-between text-sm text-gray-600">
                    <span>{cabin.bedrooms || 0} BR • {cabin.bathrooms || 0} BA</span>
                    {cabin.average_rating && (
                      <span className="text-yellow-500">★ {cabin.average_rating.toFixed(1)}</span>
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
