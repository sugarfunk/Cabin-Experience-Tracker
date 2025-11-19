# Mountain Cabin Review & Trip Planning System

A comprehensive system to track, rate, and review cabin stays in the mountains, with the ability to identify favorites based on detailed criteria, plan future trips, and potentially turn this into a public review website for others who love mountain cabin getaways.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

### Phase 1: Personal System (Current)
- **Comprehensive Cabin Database**: Track detailed information about mountain cabins
- **Multi-Dimensional Rating System**: Rate cabins across 40+ categories
- **Photo Management**: Upload, organize, and tag unlimited photos
- **Detailed Reviews**: Write comprehensive reviews with pros/cons and tips
- **Trip Planning**: Plan and track cabin trips with itineraries
- **Search & Filter**: Advanced search with multiple criteria
- **Location-Based Features**: PostGIS-powered distance calculations
- **Analytics Dashboard**: Personal statistics and insights

### Phase 2: Public Website (Planned)
- Public review platform
- User-generated content
- SEO optimization
- Affiliate integration
- Newsletter and community features

## Tech Stack

### Backend
- **Framework**: FastAPI 0.104+
- **Database**: PostgreSQL 15 with PostGIS 3.4
- **ORM**: SQLAlchemy 2.0
- **Image Storage**: MinIO (S3-compatible)
- **Cache/Queue**: Redis 7
- **Background Tasks**: Celery
- **AI/LLM**: LiteLLM (Multi-provider support)

### Frontend
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Styling**: TailwindCSS
- **Maps**: React Leaflet
- **State Management**: TanStack Query
- **Forms**: React Hook Form + Zod

### Infrastructure
- **Containerization**: Docker & Docker Compose
- **Reverse Proxy**: Nginx (production)
- **Deployment**: Self-hosted

## Quick Start

### Prerequisites
- Docker 24+ and Docker Compose
- Git
- (Optional) Node 20+ and Python 3.11+ for local development

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/Cabin-Experience-Tracker.git
cd Cabin-Experience-Tracker
```

2. **Create environment file**
```bash
cp .env.example .env
# Edit .env and set your configuration
```

3. **Start the services**
```bash
docker-compose up -d
```

4. **Access the application**
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Documentation: http://localhost:8000/api/docs
- MinIO Console: http://localhost:9001

### First Time Setup

After starting the services, you can:

1. **Create your first cabin**:
   - Visit http://localhost:8000/api/docs
   - Use the POST /api/v1/cabins endpoint
   - Or use the frontend at http://localhost:3000

2. **Configure LLM providers** (optional):
   - Add your API keys to `.env`
   - Supported: Claude, OpenAI, Gemini, Ollama

## Documentation

- [Architecture Documentation](./ARCHITECTURE.md) - Detailed system architecture
- [Setup Guide](./docs/setup.md) - Detailed installation and configuration
- [User Guide](./docs/user-guide.md) - How to use the system
- [API Documentation](http://localhost:8000/api/docs) - Interactive API docs (when running)

## Project Structure

```
cabin-experience-tracker/
├── backend/              # FastAPI backend
│   ├── app/
│   │   ├── models/      # SQLAlchemy models
│   │   ├── schemas/     # Pydantic schemas
│   │   ├── api/         # API routes
│   │   ├── services/    # Business logic
│   │   └── utils/       # Utilities
│   └── requirements.txt
├── frontend/            # React frontend
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── services/
│   └── package.json
├── docs/                # Documentation
├── docker-compose.yml   # Docker orchestration
└── README.md
```

## Development

### Backend Development

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend Development

```bash
cd frontend
npm install
npm run dev
```

### Database Migrations

```bash
# Generate migration
docker-compose exec backend alembic revision --autogenerate -m "description"

# Apply migrations
docker-compose exec backend alembic upgrade head
```

## API Overview

### Core Endpoints

**Cabins**
- `GET /api/v1/cabins` - List cabins with filtering
- `POST /api/v1/cabins` - Create cabin
- `GET /api/v1/cabins/{id}` - Get cabin details
- `PUT /api/v1/cabins/{id}` - Update cabin
- `DELETE /api/v1/cabins/{id}` - Delete cabin

**Reviews** (Coming soon)
- `GET /api/v1/reviews` - List reviews
- `POST /api/v1/reviews` - Create review
- `GET /api/v1/reviews/{id}` - Get review

**Trips** (Coming soon)
- `GET /api/v1/trips` - List trips
- `POST /api/v1/trips` - Plan trip
- `GET /api/v1/trips/{id}` - Get trip details

**AI Features** (Coming soon)
- `POST /api/v1/ai/recommendations` - Get recommendations
- `POST /api/v1/ai/review-assist` - Review writing help
- `POST /api/v1/ai/query` - Natural language queries

## Configuration

### Environment Variables

Key configuration options in `.env`:

```bash
# Database
DATABASE_URL=postgresql://user:pass@postgres:5432/cabin_tracker

# LLM API Keys
ANTHROPIC_API_KEY=your-key
OPENAI_API_KEY=your-key
DEFAULT_LLM_PROVIDER=claude

# Image Settings
MAX_IMAGE_SIZE_MB=10
IMAGE_QUALITY=85

# Location
DEFAULT_HOME_LOCATION=33.7490,-84.3880  # Atlanta, GA
```

See `.env.example` for all options.

## Roadmap

### Phase 1: MVP (Current)
- [x] Project structure and architecture
- [x] Database models
- [x] Core cabin API
- [x] Basic frontend
- [x] Photo upload system (complete with MinIO integration)
- [x] Review system with 40+ rating categories
- [x] Trip planning with activity logging
- [x] Analytics and insights API
- [ ] LLM integration (AI recommendations)
- [ ] Frontend UI components
- [ ] Search and filtering UI
- [ ] Map integration (Leaflet)

### Phase 1.5: Enhanced Personal
- [ ] Advanced AI recommendations
- [ ] Data export/import
- [ ] Mobile responsive design
- [ ] Dark mode
- [ ] Backup system

### Phase 2: Public Website
- [ ] User authentication
- [ ] Public/private content
- [ ] SEO optimization
- [ ] Static site generation
- [ ] Affiliate links
- [ ] Newsletter integration

### Phase 3: Community
- [ ] User submissions
- [ ] Comments and discussions
- [ ] Voting system
- [ ] Moderation tools

## Contributing

This is currently a personal project. If you're interested in contributing or have suggestions, please open an issue.

## License

MIT License - see LICENSE file for details

## Support

For issues or questions:
- Create an issue on GitHub
- Check the [documentation](./docs/)
- Review the [API docs](http://localhost:8000/api/docs)

## Acknowledgments

Built for mountain lovers who want to track and remember their cabin experiences!

---

**Happy Cabin Tracking!** 🏔️🏡
