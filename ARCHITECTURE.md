# Mountain Cabin Review System - Architecture

## Overview
A comprehensive cabin tracking and review system that evolves from a personal tool to a public review website.

## Tech Stack Decisions

### Backend: FastAPI
**Why FastAPI over Django:**
- API-first design (critical for future public website)
- High performance and async support
- Automatic OpenAPI documentation
- Modern Python features (type hints, async/await)
- Easy integration with ML/AI libraries
- Better for microservices if needed later

### Database: PostgreSQL 15+ with PostGIS
**Features used:**
- PostGIS for location queries (distance, proximity)
- JSONB for flexible rating data
- Full-text search for reviews
- Array types for tags
- Robust indexing for fast queries

### Frontend: React 18+
**Why React:**
- Mature ecosystem
- Excellent image gallery libraries
- Strong mapping library support
- Component reusability
- Large community for complex UI needs

### Image Management: MinIO (S3-compatible)
**Approach:**
- Self-hosted object storage
- Automatic image optimization pipeline
- Multiple size variants (thumbnail, medium, full)
- CDN-ready for public phase
- Organized by cabin/trip/category

### Multi-LLM: LiteLLM
**Integration:**
- Unified API for Claude, OpenAI, Gemini, Ollama
- Fallback mechanisms
- Cost tracking
- Rate limiting
- Model selection per feature

### Deployment: Docker Compose
**Services:**
- FastAPI backend (uvicorn)
- PostgreSQL + PostGIS
- MinIO (image storage)
- Redis (caching, background jobs)
- React frontend (nginx)
- Celery (background tasks)

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend (React)                     │
│  ┌─────────────┬─────────────┬─────────────┬─────────────┐ │
│  │   Cabin     │   Review    │    Trip     │  Analytics  │ │
│  │ Management  │   System    │  Planning   │  Dashboard  │ │
│  └─────────────┴─────────────┴─────────────┴─────────────┘ │
└───────────────────────────┬─────────────────────────────────┘
                            │ REST API
┌───────────────────────────┴─────────────────────────────────┐
│                    Backend (FastAPI)                         │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              API Routes & Controllers                │   │
│  └─────────────────────────────────────────────────────┘   │
│  ┌──────────────┬───────────────┬────────────────────┐     │
│  │   Business   │   AI/LLM      │   Image            │     │
│  │   Logic      │   Services    │   Processing       │     │
│  └──────────────┴───────────────┴────────────────────┘     │
│  ┌─────────────────────────────────────────────────────┐   │
│  │              Data Access Layer (ORM)                 │   │
│  └─────────────────────────────────────────────────────┘   │
└───────────────────────────┬─────────────────────────────────┘
                            │
┌───────────────────────────┴─────────────────────────────────┐
│                    Data & Storage Layer                      │
│  ┌──────────────┬──────────────┬──────────────┬─────────┐  │
│  │ PostgreSQL + │    MinIO     │    Redis     │ Celery  │  │
│  │   PostGIS    │  (Images)    │  (Cache)     │ Worker  │  │
│  └──────────────┴──────────────┴──────────────┴─────────┘  │
└─────────────────────────────────────────────────────────────┘
```

## Database Schema (Core Models)

### Cabin
- Basic info (name, location, coordinates, booking platform)
- Size details (bedrooms, bathrooms, occupancy)
- Features (pet-friendly, accessibility)
- Pricing (stored per booking, not static)
- Links and external IDs

### Location
- Geographic data (PostGIS point)
- Region classification (zone, mountain range)
- Nearest town
- Driving distances
- Elevation

### Photo
- Cabin reference
- Image URLs (original, sizes)
- Category/tags
- Upload date
- Metadata (EXIF if available)
- Display order

### Review
- Cabin reference
- Trip reference
- Overall rating
- Date of stay
- Weather, season
- Companions
- Free-form content
- Structured pros/cons

### Rating
- Review reference
- Category (from rating system)
- Score (1-5)
- Notes (optional)

### Trip
- Cabin reference
- Dates (planned/actual)
- Status (planning, booked, completed)
- Budget tracking
- Itinerary
- Packing list
- Activity log

### ActivityLog
- Trip reference
- Activity type (hike, restaurant, etc.)
- Name, rating
- Notes
- Distance/stats

### Collection
- User-created lists
- Cabin references (many-to-many)
- Purpose (favorites, want-to-visit, etc.)

### User (for Phase 2)
- Authentication
- Profile
- Preferences
- Privacy settings

## API Design

### RESTful Endpoints

**Cabins:**
- `GET /api/cabins` - List/search cabins
- `POST /api/cabins` - Create cabin
- `GET /api/cabins/{id}` - Get cabin details
- `PUT /api/cabins/{id}` - Update cabin
- `DELETE /api/cabins/{id}` - Delete cabin
- `GET /api/cabins/{id}/photos` - Get cabin photos
- `POST /api/cabins/{id}/photos` - Upload photos
- `GET /api/cabins/{id}/reviews` - Get cabin reviews
- `GET /api/cabins/search` - Advanced search
- `POST /api/cabins/compare` - Compare multiple cabins

**Reviews:**
- `GET /api/reviews` - List reviews
- `POST /api/reviews` - Create review
- `GET /api/reviews/{id}` - Get review
- `PUT /api/reviews/{id}` - Update review
- `DELETE /api/reviews/{id}` - Delete review

**Trips:**
- `GET /api/trips` - List trips
- `POST /api/trips` - Plan trip
- `GET /api/trips/{id}` - Get trip details
- `PUT /api/trips/{id}` - Update trip
- `DELETE /api/trips/{id}` - Delete trip

**Analytics:**
- `GET /api/analytics/stats` - Personal stats
- `GET /api/analytics/insights` - Cabin insights
- `GET /api/analytics/trends` - Trend analysis

**AI Features:**
- `POST /api/ai/recommendations` - Get cabin recommendations
- `POST /api/ai/review-assist` - Help write review
- `POST /api/ai/query` - Natural language query
- `POST /api/ai/summary` - Generate trip summary

**Collections:**
- `GET /api/collections` - List collections
- `POST /api/collections` - Create collection
- `PUT /api/collections/{id}` - Update collection
- `POST /api/collections/{id}/cabins` - Add cabin to collection

## Image Processing Pipeline

1. **Upload:**
   - Client uploads original image
   - Store in MinIO (original/)
   - Queue processing job

2. **Processing (Celery worker):**
   - Extract EXIF data
   - Auto-rotate based on orientation
   - Generate sizes:
     - Thumbnail: 300x300 (crop)
     - Medium: 1200x800 (fit)
     - Large: 2400x1600 (fit)
     - Original: stored as-is
   - Optimize (reduce quality, strip metadata)
   - Store variants in MinIO

3. **Serving:**
   - Direct MinIO URLs for development
   - CloudFlare/CDN for production
   - Lazy loading in frontend
   - Progressive image loading

## AI/LLM Integration Architecture

### LiteLLM Configuration
```python
# Support multiple providers
providers:
  - claude-3-5-sonnet (recommendations, complex analysis)
  - gpt-4-turbo (content generation)
  - ollama/llama3 (local, fast queries)
  - gemini-pro (backup)
```

### AI Features Implementation

**1. Smart Recommendations:**
- Embedding-based similarity search
- User preference learning
- Context-aware suggestions
- Seasonal optimization

**2. Review Assistance:**
- Prompt engineering for review generation
- Structured data extraction
- Tone and style consistency
- Multi-language support (future)

**3. Natural Language Queries:**
- Query parsing and intent detection
- SQL generation from natural language
- Result formatting
- Conversational context

## Search & Filter Architecture

### Full-Text Search (PostgreSQL)
- tsvector columns for cabin descriptions, reviews
- GIN indexes for fast searching
- Ranked results

### Location-Based Search (PostGIS)
- Distance queries (`ST_Distance`)
- Bounding box searches
- Nearest N cabins
- Within region queries

### Filtering System
- Multi-criteria filtering
- Range queries (price, rating)
- Boolean filters (has hot tub, pet-friendly)
- Tag-based filtering

### Performance Optimization
- Materialized views for common queries
- Redis caching for popular searches
- Query result pagination
- Lazy loading

## Security & Privacy

### Phase 1 (Personal Use)
- Basic auth (password protected)
- No user registration
- Single admin account
- All data private

### Phase 2 (Public Website)
- User authentication (JWT tokens)
- Role-based access control (admin, verified reviewer, public)
- Content moderation
- Privacy controls (hide dates, prices, locations)
- Rate limiting
- SQL injection prevention (parameterized queries)
- XSS prevention (input sanitization)
- CSRF protection
- Secure file uploads (type validation, size limits)

## Data Backup & Export

### Backup Strategy
- Daily PostgreSQL dumps
- MinIO bucket sync to backup location
- Configuration backup
- Automated backup testing

### Export Formats
- JSON (full data export)
- CSV (tabular data)
- PDF (formatted reviews)
- HTML (static site generation for Phase 2)

## Performance Targets

### Backend
- API response time: < 100ms (p95)
- Search queries: < 200ms
- Image upload: < 5s for processing
- AI queries: < 3s (depending on model)

### Frontend
- Initial load: < 2s
- Time to interactive: < 3s
- Image gallery load: Progressive, < 1s for first images
- Search results: < 500ms

### Database
- Connection pooling
- Query optimization
- Index coverage > 90%
- Cache hit ratio > 80%

## Development Phases

### Phase 1: Personal System (MVP)
**Goal:** Functional personal cabin tracking
- Core cabin CRUD
- Basic review system
- Photo upload and gallery
- Simple search
- Local deployment

### Phase 1.5: Enhanced Personal
**Goal:** Full-featured personal tool
- Complete rating system
- Trip planning
- Analytics dashboard
- AI recommendations
- Advanced search
- Map integration

### Phase 2: Public Website
**Goal:** Public review platform
- User registration
- Public/private content
- SEO optimization
- Affiliate links
- Social features
- Newsletter
- Static site generation

### Phase 3: Community Platform
**Goal:** User-generated content
- User-submitted reviews
- Comments and discussions
- Voting/helpful markers
- Verified reviews
- Moderation tools

## Technology Versions

- Python: 3.11+
- FastAPI: 0.104+
- PostgreSQL: 15+
- PostGIS: 3.4+
- React: 18+
- Node: 20+
- Docker: 24+
- Redis: 7+
- MinIO: Latest

## File Structure

```
cabin-experience-tracker/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models/
│   │   │   ├── cabin.py
│   │   │   ├── review.py
│   │   │   ├── trip.py
│   │   │   └── ...
│   │   ├── schemas/
│   │   │   ├── cabin.py
│   │   │   └── ...
│   │   ├── api/
│   │   │   ├── routes/
│   │   │   │   ├── cabins.py
│   │   │   │   ├── reviews.py
│   │   │   │   └── ...
│   │   │   └── dependencies.py
│   │   ├── services/
│   │   │   ├── cabin_service.py
│   │   │   ├── llm_service.py
│   │   │   ├── image_service.py
│   │   │   └── ...
│   │   └── utils/
│   ├── tests/
│   ├── alembic/
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── hooks/
│   │   ├── contexts/
│   │   └── utils/
│   ├── public/
│   ├── package.json
│   └── Dockerfile
├── docker-compose.yml
├── docker-compose.prod.yml
├── .env.example
├── README.md
├── ARCHITECTURE.md
└── docs/
    ├── setup.md
    ├── user-guide.md
    └── api-documentation.md
```

## Next Steps

1. Set up project structure
2. Configure Docker environment
3. Create database models
4. Build core API endpoints
5. Set up frontend boilerplate
6. Implement photo upload
7. Build rating system
8. Add search functionality
9. Integrate LLM features
10. Create analytics
11. Polish UI/UX
12. Deploy and document
