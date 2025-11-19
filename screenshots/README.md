# UI Screenshots

This directory will contain screenshots of the application once it's deployed with sample data.

## Pages Implemented

### 1. Homepage Dashboard (/)
**Features:**
- Hero section with welcoming message
- 4 quick stats cards showing:
  - Total cabins tracked
  - Total trips completed
  - Total nights in cabins
  - Average rating across all cabins
- Upcoming trips section (next 3 trips)
- Recently added cabins section (last 3 cabins)
- Quick action cards for common tasks:
  - Add a Cabin
  - Plan a Trip
  - View Analytics

**Screenshot:** `homepage.png` (to be added)

### 2. Cabin List Page (/cabins)
**Features:**
- Search bar for filtering by name
- Filter dropdowns:
  - Zone/Region filter
  - Pet-friendly toggle
  - Bookmarked/Favorites toggle
- Sorting options (Recent, Name, Rating)
- Grid layout with cabin cards showing:
  - Cover photo
  - Cabin name and nickname
  - Location (zone/state)
  - Star rating
  - Quick info (bedrooms, bathrooms)
- Empty state with CTA to add first cabin

**Screenshot:** `cabin-list.png` (to be added)

### 3. Cabin Detail Page (/cabins/:id)
**Features:**
- Large header with cabin name
- Photo gallery section
- Reviews section with all reviews displayed
- Trips section showing visit history
- Sidebar containing:
  - Quick info (bedrooms, bathrooms, guests)
  - Amenities list with icons
  - Pricing information
  - Location details
- Action buttons: Edit, Delete, Toggle Bookmark
- Related cabins suggestions

**Screenshot:** `cabin-detail.png` (to be added)

### 4. Add/Edit Cabin Form (/cabins/new, /cabins/:id/edit)
**Features:**
- Comprehensive form with sections:
  - Basic Information (name, nickname)
  - Location (address, city, state, zone, coordinates)
  - Property Details (bedrooms, bathrooms, max guests, square feet)
  - Amenities (checkboxes for all amenity types)
  - Accessibility features
  - Pricing (nightly rate, cleaning fee, other costs)
  - Booking information (platform, URL)
  - Personal notes
- Form validation with error messages
- Submit and Cancel buttons
- Auto-save indicators

**Screenshot:** `cabin-form.png` (to be added)

### 5. Trip List Page (/trips)
**Features:**
- Header with trip count
- Status filter dropdown (wishlist, researching, planning, booked, completed, cancelled)
- Trip cards displaying:
  - Trip name
  - Status badge (color-coded)
  - Check-in and check-out dates (planned vs actual)
  - Budget information
  - Activity count
  - Photo count
  - Trip notes preview
- Empty state encouraging trip planning
- "Plan Trip" CTA button

**Screenshot:** `trips.png` (to be added)

### 6. Trip Detail Page (/trips/:id)
**Features:**
- Trip header with name and status
- Main content area:
  - Trip details card (dates, duration)
  - Notes section
  - Activities list with:
    - Activity name
    - Type (hike, run, restaurant, etc.)
    - Rating
    - Distance/elevation (for outdoor activities)
    - Notes
- Sidebar:
  - Budget information (estimated vs actual)
  - Booking details (platform, confirmation number, URL)
  - Photo count
- Action buttons: Edit Trip, Delete Trip, Add Activity
- Link to cabin

**Screenshot:** `trip-detail.png` (to be added)

### 7. Reviews Page (/reviews)
**Features:**
- List of all reviews across all cabins
- Each review card shows:
  - Cabin name (linked)
  - Overall star rating
  - Review title
  - Summary text
  - Check-in/out dates
  - Season
  - Nights stayed
  - Pros (up to 3 displayed)
  - Would recommend badge
  - Review creation date
- Empty state when no reviews exist
- Filter by cabin (future enhancement)

**Screenshot:** `reviews.png` (to be added)

### 8. Analytics Dashboard (/analytics)
**Features:**
- Personal statistics grid:
  - Total cabins tracked
  - Total trips
  - Total nights
  - Total spending
  - Average rating (with star display)
  - Cabins with 5-star ratings
- Most visited zones section
- Top rated cabins table with:
  - Cabin name
  - Zone
  - Average rating
  - Number of visits
- Activity statistics:
  - Total hiking miles
  - Total running miles
  - Restaurants visited
- Trends (future: charts showing visits over time)
- Empty state with suggestions to add data

**Screenshot:** `analytics.png` (to be added)

## Design System

**Colors:**
- Primary Green: #059669 (green-600)
- Secondary Blue: #2563eb (blue-600)
- Accent Purple: #9333ea (purple-600)
- Warning Yellow: #eab308 (yellow-500)
- Error Red: #dc2626 (red-600)
- Text: #111827 (gray-900)
- Background: #f9fafb (gray-50)

**Typography:**
- Headings: System font stack (sans-serif)
- Body: System font stack
- Monospace: For data/numbers

**Components:**
- Cards with rounded corners and shadows
- Buttons with hover states and transitions
- Toast notifications for user feedback
- Loading spinners for async operations
- Empty states with helpful CTAs
- Form inputs with validation states
- Badges for status indicators

## Responsive Design

All pages are fully responsive:
- **Desktop (1920px+)**: Full multi-column layouts
- **Laptop (1280px-1920px)**: Optimized layouts
- **Tablet (768px-1280px)**: Adjusted grid columns
- **Mobile (320px-768px)**: Single column stacked layouts

## Accessibility

- Semantic HTML throughout
- ARIA labels where needed
- Keyboard navigation support
- Color contrast compliance
- Focus indicators
- Screen reader friendly

## To Add Screenshots

Once the application is running with sample data:

1. Start the application: `docker-compose up`
2. Add sample data (cabins, trips, reviews)
3. Navigate to each page
4. Take screenshots at 1920x1080 resolution
5. Save in this directory with the names referenced above
6. Screenshots should show realistic data to help users understand the interface

## Screenshot Naming Convention

- `homepage.png` - Homepage dashboard
- `cabin-list.png` - Cabin list page
- `cabin-detail.png` - Cabin detail page
- `cabin-form.png` - Add/edit cabin form
- `trips.png` - Trip list page
- `trip-detail.png` - Trip detail page
- `reviews.png` - Reviews list page
- `analytics.png` - Analytics dashboard
