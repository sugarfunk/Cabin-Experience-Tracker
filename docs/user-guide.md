# User Guide

Complete guide to using the Mountain Cabin Review System.

## Table of Contents
1. [Getting Started](#getting-started)
2. [Managing Cabins](#managing-cabins)
3. [Writing Reviews](#writing-reviews)
4. [Photo Management](#photo-management)
5. [Trip Planning](#trip-planning)
6. [Search and Discovery](#search-and-discovery)
7. [AI Features](#ai-features)
8. [Analytics](#analytics)
9. [Data Management](#data-management)

## Getting Started

### First Login

1. Navigate to http://localhost:3000
2. You'll see the homepage with options to browse cabins
3. Click "Browse Cabins" to see your cabin collection
4. Or visit the API docs at http://localhost:8000/api/docs

### Quick Tour

The system is organized into several main areas:

- **Cabins**: Your database of mountain cabins
- **Reviews**: Detailed reviews and ratings
- **Trips**: Plan and track cabin trips
- **Photos**: Organize cabin images
- **Analytics**: Insights and statistics
- **Collections**: Custom cabin lists

## Managing Cabins

### Adding a New Cabin

#### Via API (http://localhost:8000/api/docs)

1. Navigate to POST /api/v1/cabins
2. Click "Try it out"
3. Fill in the cabin details:

```json
{
  "name": "Mountain View Retreat",
  "nickname": "The Cozy Cabin",
  "state": "North Carolina",
  "region": "Blue Ridge Mountains",
  "town": "Asheville",
  "zone": "Blue Ridge",
  "latitude": 35.5951,
  "longitude": -82.5515,
  "bedrooms": 2,
  "bathrooms": 2,
  "max_occupancy": 6,
  "pet_friendly": true,
  "amenities": ["hot_tub", "fire_pit", "wifi", "fireplace"],
  "booking_platform": "Airbnb",
  "listing_url": "https://airbnb.com/rooms/xxxxx",
  "price_per_night_min": 150,
  "price_per_night_max": 200,
  "description": "Beautiful mountain retreat with stunning views"
}
```

4. Click "Execute"
5. You'll get back the cabin with an ID

### Cabin Information

#### Basic Details
- **Name**: Official name or your nickname
- **Location**: State, region, town, coordinates
- **Size**: Bedrooms, bathrooms, max occupancy
- **Booking**: Platform (Airbnb, VRBO, etc.), link, price range

#### Location Features
- **Zone**: Smokies, Blue Ridge, Chattahoochee, etc.
- **Mountain Range**: Specific mountain range
- **Elevation**: Feet above sea level
- **Distance from Home**: Automatically calculated if coordinates set
- **Nearest Town**: For grocery/emergency needs

#### Amenities
Track amenities like:
- hot_tub
- fire_pit
- fireplace
- grill
- wifi
- game_room
- mountain_view
- creek_access
- hiking_trails

### Updating a Cabin

```bash
PUT /api/v1/cabins/{cabin_id}
```

Update any field. Only include fields you want to change:

```json
{
  "bookmarked": true,
  "owner_notes": "Very responsive host, easy check-in"
}
```

### Organizing Cabins

#### Bookmarks
Mark favorite cabins:
```json
{
  "bookmarked": true
}
```

#### Wishlist
Track cabins you want to visit:
```json
{
  "wishlist": true
}
```

#### Collections
Create custom lists (coming soon):
- "Top 10 All-Time"
- "Winter Getaways"
- "Anniversary Trips"
- "Best for Hiking"

## Writing Reviews

### Creating a Review

Reviews capture your complete cabin experience:

```json
{
  "cabin_id": 1,
  "checkin_date": "2024-01-15",
  "checkout_date": "2024-01-17",
  "season": "winter",
  "weather": "Cold and snowy, perfect cabin weather",
  "companions": ["partner"],
  "trip_purpose": ["relaxation", "hiking"],
  "overall_rating": 4.5,
  "would_return": "yes",
  "would_recommend": true,
  "title": "Perfect winter escape",
  "summary": "Cozy cabin with amazing views and great amenities",
  "detailed_review": "Full review text here...",
  "pros": [
    "Incredible mountain views",
    "Very clean",
    "Hot tub was perfect",
    "Great kitchen"
  ],
  "cons": [
    "Steep driveway in snow",
    "WiFi a bit slow"
  ],
  "memorable_moments": "Saw a family of deer from the deck",
  "things_to_know": "Bring 4WD in winter, driveway is steep",
  "what_to_bring": "Firewood, groceries from town",
  "local_tips": "Best BBQ in Asheville at 12 Bones",
  "price_per_night": 175,
  "cleaning_fee": 100,
  "nights_stayed": 2,
  "total_cost": 450
}
```

### Rating Categories

Rate cabins across 40+ categories (1-5 scale):

**The Cabin Itself:**
- Cleanliness
- Comfort (beds, furniture)
- Decor/aesthetics
- Kitchen quality
- Bathroom quality
- Temperature control
- WiFi/cell service
- Bed comfort

**Outdoor & Amenities:**
- Deck/patio quality
- Hot tub
- Fire pit
- Grill quality
- Privacy from neighbors

**Views & Setting:**
- Mountain views
- Nature immersion
- Sunrise/sunset quality
- Night sky (stargazing)
- Wildlife sightings
- Noise level
- Seasonal beauty

**Activities:**
- Hiking trail access
- Quality of nearby hikes
- Running routes
- Town proximity
- Waterfalls nearby

**Value & Logistics:**
- Value for money
- Ease of check-in/checkout
- Host responsiveness
- Listing accuracy

**Anxiety-Friendly:**
- Sense of security
- Isolation level (just right vs too remote)
- Easy navigation
- Clear instructions
- Emergency access

### Adding Ratings

After creating a review, add category ratings:

```json
{
  "review_id": 1,
  "category": "mountain_views",
  "score": 5.0,
  "notes": "360-degree mountain views from every window"
}
```

## Photo Management

### Uploading Photos

```bash
POST /api/v1/photos/upload
```

- Upload directly from your device
- Automatic size variants (thumbnail, medium, large)
- EXIF data extraction
- Organize by category

### Photo Categories

- **exterior**: Outside of cabin
- **interior**: Inside rooms
- **view**: Mountain/nature views
- **kitchen**: Kitchen details
- **bedroom**: Bedroom photos
- **bathroom**: Bathroom photos
- **deck**: Deck/patio
- **hot_tub**: Hot tub area
- **fire_pit**: Fire pit area
- **amenity**: Other amenities
- **nearby_trail**: Nearby hiking trails
- **town**: Local town/area
- **other**: Miscellaneous

### Photo Tags

Tag photos for easy searching:
- mountain_view
- sunset
- sunrise
- wildlife
- winter
- summer
- fall
- spring
- snow
- flowers

### Organizing Photos

- Set cover photo for cabin
- Mark featured photos
- Set display order
- Add captions and descriptions

## Trip Planning

### Creating a Trip

```json
{
  "cabin_id": 1,
  "name": "Winter Anniversary Trip",
  "planned_checkin": "2024-12-20",
  "planned_checkout": "2024-12-23",
  "status": "planning",
  "estimated_cost": 600,
  "companions": [
    {"name": "Partner", "type": "adult"},
    {"name": "Dog", "type": "pet"}
  ],
  "notes": "Anniversary celebration, plan special dinner"
}
```

### Trip Statuses

- **wishlist**: Want to visit someday
- **researching**: Looking into options
- **planning**: Actively planning
- **booked**: Reservation confirmed
- **completed**: Trip finished
- **cancelled**: Trip cancelled

### Itinerary Planning

```json
{
  "itinerary": [
    {
      "day": 1,
      "activities": [
        "Check in after 4pm",
        "Dinner in Asheville",
        "Hot tub"
      ]
    },
    {
      "day": 2,
      "activities": [
        "Breakfast at cabin",
        "Hike Graveyard Fields",
        "Lunch in Waynesville",
        "Sunset from deck"
      ]
    }
  ]
}
```

### Packing Lists

```json
{
  "packing_list": {
    "packed": [
      "Hiking boots",
      "Coffee and filters",
      "Dog food"
    ],
    "needed": [
      "Firewood",
      "Groceries for meals",
      "Wine"
    ]
  }
}
```

### Activity Tracking

Log activities during your trip:

```json
{
  "trip_id": 1,
  "activity_type": "hike",
  "name": "Graveyard Fields Trail",
  "date": "2024-12-21",
  "rating": 5.0,
  "distance": 3.2,
  "elevation_gain": 500,
  "duration": 120,
  "difficulty": "moderate",
  "notes": "Beautiful waterfall, not too crowded in winter",
  "would_recommend": true,
  "external_url": "https://alltrails.com/trail/..."
}
```

Activity types:
- hike
- run
- restaurant
- town_visit
- waterfall
- scenic_drive
- brewery
- winery
- shopping

## Search and Discovery

### Basic Search

```bash
GET /api/v1/cabins?search=mountain+view
```

Searches cabin names, descriptions, zones, and regions.

### Filtering

```bash
GET /api/v1/cabins?zone=Blue Ridge&min_bedrooms=2&pet_friendly=true
```

Available filters:
- `zone`: Mountain zone
- `state`: State
- `region`: Specific region
- `min_bedrooms`, `max_bedrooms`: Bedroom range
- `min_bathrooms`: Minimum bathrooms
- `pet_friendly`: Pet-friendly only
- `min_rating`: Minimum average rating
- `max_distance`: Maximum miles from home
- `min_price`, `max_price`: Price range
- `bookmarked`: Bookmarked only
- `wishlist`: Wishlist only

### Sorting

```bash
GET /api/v1/cabins?sort_by=rating&sort_order=desc
```

Sort by:
- `created_at`: Date added (default)
- `name`: Alphabetical
- `rating`: Average rating
- `distance`: Distance from home
- `price`: Price per night

### Find Similar Cabins

```bash
GET /api/v1/cabins/{cabin_id}/nearby
```

Finds cabins in the same zone with similar characteristics.

## AI Features

### Smart Recommendations

Get personalized cabin recommendations:

```bash
POST /api/v1/ai/recommendations
{
  "preferences": "hot tub, mountain views, under $200/night",
  "purpose": "relaxation",
  "season": "winter"
}
```

### Review Writing Assistant

Get help writing reviews:

```bash
POST /api/v1/ai/review-assist
{
  "cabin_id": 1,
  "notes": "Great cabin, loved the views and hot tub. Kitchen was well-equipped. WiFi was slow."
}
```

Returns structured review suggestions.

### Natural Language Queries

Ask questions in plain English:

```bash
POST /api/v1/ai/query
{
  "query": "Show me cabins with great mountain views under $200/night near Asheville"
}
```

### Trip Summaries

Generate trip reports:

```bash
POST /api/v1/ai/summary
{
  "trip_id": 1
}
```

Creates shareable trip summaries from your photos, activities, and notes.

## Analytics

### Personal Statistics

View your cabin stats:

```bash
GET /api/v1/analytics/stats
```

Shows:
- Total cabins tracked
- Total nights in cabins
- Total spent
- Average ratings
- Most visited regions
- Favorite season

### Cabin Insights

```bash
GET /api/v1/analytics/insights
```

Discover:
- Best overall cabins
- Best value cabins
- Best views
- Best for specific activities
- Hidden gems

### Trend Analysis

```bash
GET /api/v1/analytics/trends
```

Track:
- Rating trends over time
- Spending patterns
- Regional preferences
- Seasonal patterns

## Data Management

### Exporting Data

Export your entire cabin database:

```bash
GET /api/v1/export?format=json
GET /api/v1/export?format=csv
```

### Importing Data

Import cabins from CSV or other sources:

```bash
POST /api/v1/import
```

### Backup

Regular backups are important:

```bash
# Database backup
docker-compose exec postgres pg_dump -U cabin_user cabin_tracker > backup.sql

# Photos backup
docker cp cabin_minio:/data/cabin-photos ./photo-backup
```

## Tips and Best Practices

### For Best Results

1. **Add cabins immediately after booking**: Details are fresh
2. **Take lots of photos**: Different times of day, seasons
3. **Write reviews soon after checkout**: While memories are fresh
4. **Use consistent tags**: Makes searching easier
5. **Track all costs**: Helps with budgeting
6. **Log activities**: Great for trip planning
7. **Update ratings over time**: Preferences change

### Organization

1. **Use zones consistently**: Pick a system and stick to it
2. **Tag photos thoroughly**: Easier to find later
3. **Create collections**: Group cabins by purpose
4. **Add local tips**: You'll forget otherwise
5. **Track what to bring**: Build your master packing list

### Privacy

For Phase 2 public website:
- Mark reviews as private to keep personal
- Anonymize dates if desired
- Hide pricing if preferred
- Control which photos are public

## Getting Help

- **API Documentation**: http://localhost:8000/api/docs
- **Architecture Guide**: See ARCHITECTURE.md
- **Setup Issues**: See setup.md
- **GitHub Issues**: Report bugs or request features

---

**Enjoy tracking your cabin adventures!** 🏔️
