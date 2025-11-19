import { useState, useEffect } from 'react'
import { useNavigate, useParams, Link } from 'react-router-dom'
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query'
import { cabinsApi } from '../services/api'
import Layout from '../components/Layout'
import toast from 'react-hot-toast'

export default function CabinFormPage() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const queryClient = useQueryClient()
  const isEditing = !!id
  const cabinId = parseInt(id || '0')

  const [formData, setFormData] = useState({
    name: '',
    nickname: '',
    state: '',
    region: '',
    town: '',
    zone: '',
    latitude: '',
    longitude: '',
    bedrooms: '',
    bathrooms: '',
    max_occupancy: '',
    pet_friendly: false,
    amenities: [] as string[],
    booking_platform: '',
    listing_url: '',
    description: '',
    price_per_night_min: '',
    price_per_night_max: '',
    typical_cleaning_fee: '',
  })

  const { data: cabin } = useQuery({
    queryKey: ['cabin', cabinId],
    queryFn: () => cabinsApi.getById(cabinId),
    enabled: isEditing,
  })

  useEffect(() => {
    if (cabin) {
      setFormData({
        name: cabin.name || '',
        nickname: cabin.nickname || '',
        state: cabin.state || '',
        region: cabin.region || '',
        town: cabin.town || '',
        zone: cabin.zone || '',
        latitude: cabin.latitude?.toString() || '',
        longitude: cabin.longitude?.toString() || '',
        bedrooms: cabin.bedrooms?.toString() || '',
        bathrooms: cabin.bathrooms?.toString() || '',
        max_occupancy: cabin.max_occupancy?.toString() || '',
        pet_friendly: cabin.pet_friendly || false,
        amenities: cabin.amenities || [],
        booking_platform: cabin.booking_platform || '',
        listing_url: cabin.listing_url || '',
        description: cabin.description || '',
        price_per_night_min: cabin.price_per_night_min?.toString() || '',
        price_per_night_max: cabin.price_per_night_max?.toString() || '',
        typical_cleaning_fee: cabin.typical_cleaning_fee?.toString() || '',
      })
    }
  }, [cabin])

  const createMutation = useMutation({
    mutationFn: cabinsApi.create,
    onSuccess: (data) => {
      toast.success('Cabin created successfully!')
      queryClient.invalidateQueries({ queryKey: ['cabins'] })
      navigate(`/cabins/${data.id}`)
    },
    onError: () => {
      toast.error('Failed to create cabin')
    },
  })

  const updateMutation = useMutation({
    mutationFn: (data: any) => cabinsApi.update(cabinId, data),
    onSuccess: () => {
      toast.success('Cabin updated successfully!')
      queryClient.invalidateQueries({ queryKey: ['cabin', cabinId] })
      navigate(`/cabins/${cabinId}`)
    },
    onError: () => {
      toast.error('Failed to update cabin')
    },
  })

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()

    const data = {
      name: formData.name,
      nickname: formData.nickname || undefined,
      state: formData.state || undefined,
      region: formData.region || undefined,
      town: formData.town || undefined,
      zone: formData.zone || undefined,
      latitude: formData.latitude ? parseFloat(formData.latitude) : undefined,
      longitude: formData.longitude ? parseFloat(formData.longitude) : undefined,
      bedrooms: formData.bedrooms ? parseInt(formData.bedrooms) : undefined,
      bathrooms: formData.bathrooms ? parseFloat(formData.bathrooms) : undefined,
      max_occupancy: formData.max_occupancy ? parseInt(formData.max_occupancy) : undefined,
      pet_friendly: formData.pet_friendly,
      amenities: formData.amenities,
      booking_platform: formData.booking_platform || undefined,
      listing_url: formData.listing_url || undefined,
      description: formData.description || undefined,
      price_per_night_min: formData.price_per_night_min
        ? parseFloat(formData.price_per_night_min)
        : undefined,
      price_per_night_max: formData.price_per_night_max
        ? parseFloat(formData.price_per_night_max)
        : undefined,
      typical_cleaning_fee: formData.typical_cleaning_fee
        ? parseFloat(formData.typical_cleaning_fee)
        : undefined,
    }

    if (isEditing) {
      updateMutation.mutate(data)
    } else {
      createMutation.mutate(data)
    }
  }

  const amenityOptions = [
    'hot_tub',
    'fire_pit',
    'grill',
    'wifi',
    'fireplace',
    'game_room',
    'deck',
    'mountain_view',
    'creek_access',
    'hiking_trails',
  ]

  const toggleAmenity = (amenity: string) => {
    setFormData((prev) => ({
      ...prev,
      amenities: prev.amenities.includes(amenity)
        ? prev.amenities.filter((a) => a !== amenity)
        : [...prev.amenities, amenity],
    }))
  }

  return (
    <Layout>
      <div className="max-w-4xl mx-auto">
        <div className="mb-6">
          <Link to="/cabins" className="text-green-600 hover:text-green-700 text-sm mb-2 inline-block">
            ← Back to cabins
          </Link>
          <h1 className="text-3xl font-bold text-gray-900">
            {isEditing ? 'Edit Cabin' : 'Add New Cabin'}
          </h1>
        </div>

        <form onSubmit={handleSubmit} className="bg-white rounded-lg shadow p-6 space-y-6">
          {/* Basic Info */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Basic Information</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div className="md:col-span-2">
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Cabin Name *
                </label>
                <input
                  type="text"
                  required
                  value={formData.name}
                  onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="e.g., Mountain View Retreat"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Nickname
                </label>
                <input
                  type="text"
                  value={formData.nickname}
                  onChange={(e) => setFormData({ ...formData, nickname: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="e.g., The Cozy Cabin"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Booking Platform
                </label>
                <select
                  value={formData.booking_platform}
                  onChange={(e) => setFormData({ ...formData, booking_platform: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                >
                  <option value="">Select...</option>
                  <option value="Airbnb">Airbnb</option>
                  <option value="VRBO">VRBO</option>
                  <option value="Direct">Direct</option>
                  <option value="Other">Other</option>
                </select>
              </div>
            </div>
          </div>

          {/* Location */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Location</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">State</label>
                <input
                  type="text"
                  value={formData.state}
                  onChange={(e) => setFormData({ ...formData, state: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="e.g., North Carolina"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Zone</label>
                <select
                  value={formData.zone}
                  onChange={(e) => setFormData({ ...formData, zone: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                >
                  <option value="">Select...</option>
                  <option value="Blue Ridge">Blue Ridge</option>
                  <option value="Smokies">Smokies</option>
                  <option value="Chattahoochee">Chattahoochee</option>
                </select>
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Region</label>
                <input
                  type="text"
                  value={formData.region}
                  onChange={(e) => setFormData({ ...formData, region: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="e.g., Western NC"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Town</label>
                <input
                  type="text"
                  value={formData.town}
                  onChange={(e) => setFormData({ ...formData, town: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="e.g., Asheville"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Latitude</label>
                <input
                  type="number"
                  step="any"
                  value={formData.latitude}
                  onChange={(e) => setFormData({ ...formData, latitude: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="35.5951"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Longitude</label>
                <input
                  type="number"
                  step="any"
                  value={formData.longitude}
                  onChange={(e) => setFormData({ ...formData, longitude: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                  placeholder="-82.5515"
                />
              </div>
            </div>
          </div>

          {/* Size & Capacity */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Size & Capacity</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Bedrooms</label>
                <input
                  type="number"
                  value={formData.bedrooms}
                  onChange={(e) => setFormData({ ...formData, bedrooms: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Bathrooms</label>
                <input
                  type="number"
                  step="0.5"
                  value={formData.bathrooms}
                  onChange={(e) => setFormData({ ...formData, bathrooms: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Max Occupancy</label>
                <input
                  type="number"
                  value={formData.max_occupancy}
                  onChange={(e) => setFormData({ ...formData, max_occupancy: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>
            </div>

            <div className="mt-4">
              <label className="inline-flex items-center">
                <input
                  type="checkbox"
                  checked={formData.pet_friendly}
                  onChange={(e) => setFormData({ ...formData, pet_friendly: e.target.checked })}
                  className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                />
                <span className="ml-2 text-sm text-gray-700">Pet Friendly</span>
              </label>
            </div>
          </div>

          {/* Amenities */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Amenities</h2>
            <div className="grid grid-cols-2 md:grid-cols-3 gap-3">
              {amenityOptions.map((amenity) => (
                <label key={amenity} className="inline-flex items-center">
                  <input
                    type="checkbox"
                    checked={formData.amenities.includes(amenity)}
                    onChange={() => toggleAmenity(amenity)}
                    className="rounded border-gray-300 text-green-600 focus:ring-green-500"
                  />
                  <span className="ml-2 text-sm text-gray-700">
                    {amenity.replace('_', ' ')}
                  </span>
                </label>
              ))}
            </div>
          </div>

          {/* Pricing */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Pricing (Optional)</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Min $/Night</label>
                <input
                  type="number"
                  value={formData.price_per_night_min}
                  onChange={(e) => setFormData({ ...formData, price_per_night_min: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Max $/Night</label>
                <input
                  type="number"
                  value={formData.price_per_night_max}
                  onChange={(e) => setFormData({ ...formData, price_per_night_max: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>

              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">Cleaning Fee</label>
                <input
                  type="number"
                  value={formData.typical_cleaning_fee}
                  onChange={(e) => setFormData({ ...formData, typical_cleaning_fee: e.target.value })}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
                />
              </div>
            </div>
          </div>

          {/* Listing URL */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Listing URL</label>
            <input
              type="url"
              value={formData.listing_url}
              onChange={(e) => setFormData({ ...formData, listing_url: e.target.value })}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
              placeholder="https://airbnb.com/..."
            />
          </div>

          {/* Description */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">Description</label>
            <textarea
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              rows={4}
              className="w-full px-3 py-2 border border-gray-300 rounded-md focus:ring-green-500 focus:border-green-500"
              placeholder="Describe your cabin experience..."
            />
          </div>

          {/* Actions */}
          <div className="flex gap-3 pt-4">
            <button
              type="submit"
              disabled={createMutation.isPending || updateMutation.isPending}
              className="px-6 py-2 bg-green-600 text-white rounded-md hover:bg-green-700 disabled:opacity-50"
            >
              {createMutation.isPending || updateMutation.isPending
                ? 'Saving...'
                : isEditing
                ? 'Update Cabin'
                : 'Create Cabin'}
            </button>
            <Link
              to={isEditing ? `/cabins/${cabinId}` : '/cabins'}
              className="px-6 py-2 bg-gray-200 text-gray-700 rounded-md hover:bg-gray-300"
            >
              Cancel
            </Link>
          </div>
        </form>
      </div>
    </Layout>
  )
}
