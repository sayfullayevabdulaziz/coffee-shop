# Coffee Shop API

A modern, scalable REST API for a coffee shop management system built with FastAPI, featuring asynchronous operations, background task processing, and comprehensive authentication.

## Architecture

### Overview

The application follows a **layered architecture** pattern with clear separation of concerns:

```
┌─────────────────────────────────────────────────────────┐
│                    Client Layer                          │
│              (HTTP Requests/Responses)                   │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                   API Layer                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │  Auth Routes │  │  User Routes │  │  Dependencies│  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                  Business Logic Layer                    │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │    CRUD      │  │   Security   │  │   Schemas    │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└────────────────────┬────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│                   Data Layer                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │   Models     │  │  PostgreSQL  │  │    Redis     │  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
└─────────────────────────────────────────────────────────┘
                     │
┌────────────────────▼────────────────────────────────────┐
│              Background Task Layer                       │
│  ┌──────────────┐  ┌──────────────┐                    │
│  │  TaskIQ      │  │  Scheduler   │                    │
│  └──────────────┘  └──────────────┘                    │
└─────────────────────────────────────────────────────────┘
```

### Key Architectural Patterns

1. **Dependency Injection**: FastAPI's dependency injection system manages database sessions, authentication, and Redis connections
2. **Repository Pattern**: CRUD operations abstracted through FastCRUD
3. **Schema Validation**: Pydantic models for request/response validation
4. **Async/Await**: Fully asynchronous operations for optimal performance
5. **Service Layer**: Business logic separated from API routes

## Project Structure

```
coffee-shop/
├── src/
│   ├── app/
│   │   ├── api/                    # API routes and endpoints
│   │   │   ├── deps.py             # Dependency injection functions
│   │   │   └── v1/                 # API version 1
│   │   │       ├── login.py        # Authentication endpoints
│   │   │       └── user.py         # User management endpoints
│   │   ├── core/                   # Core application configuration
│   │   │   ├── config.py           # Settings and environment variables
│   │   │   ├── db.py               # Database connection and session management
│   │   │   ├── schema.py           # Common response schemas
│   │   │   ├── security.py         # Authentication and authorization
│   │   │   ├── setup.py            # FastAPI application factory
│   │   │   └── taskiq_broker.py    # Task queue configuration
│   │   ├── crud/                   # Database operations
│   │   │   └── user.py             # User CRUD operations
│   │   ├── middlewares/            # Custom middleware
│   │   │   └── cors.py             # CORS configuration
│   │   ├── models/                 # SQLAlchemy ORM models
│   │   │   ├── base.py             # Base model with common fields
│   │   │   └── user.py             # User model
│   │   ├── schemas/                # Pydantic schemas
│   │   │   └── user.py             # User request/response schemas
│   │   ├── tasks/                  # Background tasks
│   │   │   └── scheduler.py        # Scheduled tasks
│   │   ├── utils/                  # Utility functions
│   │   │   ├── token.py            # Token management utilities
│   │   │   └── uuid6.py            # UUID7 generation
│   │   ├── exceptions.py           # Custom exception handlers
│   │   └── main.py                 # Application entry point
│   ├── migrations/                 # Alembic database migrations
│   │   └── versions/               # Migration versions
│   └── scripts/                    # Utility scripts
│       ├── create_superuser.py     # Create initial superuser
│       └── initial_db.py          # Database initialization
├── Dockerfile                      # Container image definition
├── docker-compose.yml              # Multi-container orchestration
├── pyproject.toml                  # Project dependencies and metadata
└── README.md                       # Project documentation
```

## Technologies

### Core Framework
- **FastAPI** (0.120.3+): Modern, fast web framework for building APIs with automatic OpenAPI documentation
- **Python 3.12+**: Latest Python version with enhanced async capabilities

### Database & ORM
- **PostgreSQL 17**: Robust, open-source relational database
- **SQLAlchemy 2.0** (2.0.44+): Modern ORM with async support
- **asyncpg** (0.30.0+): High-performance async PostgreSQL driver
- **Alembic** (1.17.1+): Database migration tool

### Task Queue & Scheduling
- **TaskIQ** (0.11.20+): Modern async task queue library
- **taskiq-redis** (1.1.2+): Redis broker for TaskIQ
- **taskiq-fastapi** (0.3.5+): FastAPI integration for TaskIQ

### Caching & Message Broker
- **Redis**: In-memory data store for caching and task queue

### Authentication & Security
- **python-jose** (3.5.0+): JWT token handling
- **bcrypt** (5.0.0+): Password hashing
- **pyotp** (2.9.0+): Time-based One-Time Password (TOTP) for OTP verification

### Data Validation & Serialization
- **Pydantic** (2.12.3+): Data validation using Python type annotations
- **pydantic-settings** (2.11.0+): Settings management with Pydantic
- **orjson** (3.11.4+): Fast JSON serialization/deserialization

### Database Utilities
- **fastcrud** (0.17.1+): Fast CRUD operations with SQLAlchemy

### Logging & Monitoring
- **fastapi-structlog** (0.7.0+): Structured logging integration
- **asgi-correlation-id** (4.3.4+): Request correlation ID tracking

### Production Server
- **Gunicorn** (23.0.0+): Production WSGI/ASGI HTTP server
- **Uvicorn**: ASGI server implementation

### Development Tools
- **uv**: Fast Python package installer and resolver

## Why These Technologies?

### FastAPI
- **Performance**: One of the fastest Python frameworks, comparable to Node.js and Go
- **Type Safety**: Built-in support for Python type hints with automatic validation
- **Async Support**: Native async/await support for handling concurrent requests
- **Auto Documentation**: Automatic OpenAPI/Swagger documentation generation
- **Modern Python**: Uses Python 3.12+ features and best practices

### SQLAlchemy 2.0 with Async
- **Async Performance**: Non-blocking database operations for better concurrency
- **Type Safety**: Improved type hints and IDE support
- **Flexibility**: Supports both ORM and Core query styles
- **Migration Support**: Seamless integration with Alembic

### PostgreSQL
- **Reliability**: ACID compliance and strong data integrity
- **Performance**: Excellent for complex queries and transactions
- **Features**: Rich feature set (JSON support, full-text search, etc.)
- **Scalability**: Proven track record in production environments

### TaskIQ
- **Modern Alternative**: Modern replacement for Celery with better async support
- **Type Safety**: Full type hint support for tasks
- **FastAPI Integration**: Native integration with FastAPI
- **Redis Streams**: Uses Redis Streams for reliable message delivery
- **Scheduling**: Built-in support for cron-like scheduled tasks

### Redis
- **Performance**: In-memory storage for ultra-fast operations
- **Versatility**: Used for caching, session storage, and task queue backend
- **Scalability**: Can be clustered for high availability

### Pydantic v2
- **Validation**: Automatic data validation with clear error messages
- **Performance**: Faster than v1 with improved serialization
- **Type Safety**: Strong integration with Python type system
- **Settings Management**: Built-in support for environment-based configuration

### Docker & Docker Compose
- **Consistency**: Ensures consistent development and production environments
- **Isolation**: Each service runs in its own container
- **Scalability**: Easy to scale services independently
- **Development Experience**: Single command to start entire stack

### Structlog
- **Structured Logging**: Machine-readable log format for better analysis
- **Context**: Request correlation IDs for tracing requests across services
- **Performance**: Minimal overhead compared to standard logging

## Key Features

### Authentication & Authorization
- JWT-based authentication with access and refresh tokens
- OTP (One-Time Password) verification via TOTP
- Role-based access control (superuser, regular user)
- Secure password hashing with bcrypt
- Token blacklisting via Redis for enhanced security

### User Management
- User registration with email validation
- User profile management
- Account verification workflow
- Soft delete support (prepared for future implementation)

### Background Tasks
- Scheduled task for cleaning up unverified users
- Async task processing with TaskIQ
- Redis-based task queue for reliability

### API Features
- RESTful API design
- Automatic API documentation (Swagger/OpenAPI)
- Request/response validation
- CORS support for frontend integration
- Structured logging with correlation IDs

### Database
- Database migrations with Alembic
- UUID7 primary keys for better distribution
- Timestamps (created_at, updated_at) on all models
- Prepared for soft delete functionality

## Getting Started

### Prerequisites
- Docker and Docker Compose
- Python 3.12+ (for local development)
- uv (Python package manager)

### Environment Setup

1. **Generate Secret Key**:
   ```sh
   openssl rand -hex 32
   ```

2. **Create `.env` file** (use `.env.example` as template):
   ```env
   # Application
   APP_NAME=Coffee Shop API
   APP_DESCRIPTION=Modern coffee shop management API
   APP_VERSION=0.1.0
   
   # Security
   SECRET_KEY=<your-generated-secret-key>
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   REFRESH_TOKEN_EXPIRE_DAYS=7
   TOTP_SECRET_KEY=<your-totp-secret>
   
   # Database
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=postgres
   POSTGRES_SERVER=db
   POSTGRES_PORT=5432
   POSTGRES_DB=coffee_shop
   DEBUQ_POSTGRESQL=false
   
   # Redis
   REDIS_HOST=redis
   REDIS_PORT=6379
   
   # Environment
   ENVIRONMENT=local
   
   # Admin User (for initial setup)
   ADMIN_NAME=Admin
   ADMIN_EMAIL=admin@example.com
   ADMIN_PHONE=+1234567890
   ADMIN_PASSWORD=<secure-password>
   ```

### Running with Docker Compose

1. **Start all services**:
   ```sh
   docker-compose up -d
   ```

2. **Run migrations** (if needed):
   ```sh
   docker-compose exec backend alembic upgrade head
   ```

3. **Create initial superuser** (optional):
   ```sh
   docker-compose up create_initial_data
   ```

4. **Access the API**:
   - API: http://localhost:8000
   - Swagger UI: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

### Local Development

1. **Install dependencies**:
   ```sh
   uv sync
   ```

2. **Activate virtual environment**:
   ```sh
   source .venv/bin/activate
   ```

3. **Run database migrations**:
   ```sh
   alembic upgrade head
   ```

4. **Start development server**:
   ```sh
   uvicorn src.app.main:app --reload
   ```

## API Endpoints

### Authentication
- `POST /api/v1/auth/signup` - User registration
- `POST /api/v1/auth/login` - User login
- `POST /api/v1/auth/refresh` - Refresh access token
- `POST /api/v1/auth/verify` - Verify user with OTP

### User Management
- `GET /api/v1/user/me` - Get current user profile
- `GET /api/v1/user/list/` - List all users (superuser only)
- `GET /api/v1/user/{user_id}` - Get user by ID (superuser only)
- `PATCH /api/v1/user/{user_id}` - Update user (superuser only)
- `DELETE /api/v1/user/{user_id}` - Delete user (superuser only)

## Development

### Running Tests
```sh
# Run tests with pytest
pytest
```

### Database Migrations
```sh
# Create a new migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback migration
alembic downgrade -1
```

### Code Quality
```sh
# Format code with ruff/black
ruff format .

# Lint code
ruff check .
```

## Production Deployment

### Using Gunicorn

Update `docker-compose.yml` or `Dockerfile` to use Gunicorn:

```yaml
command: gunicorn src.app.main:app -w 4 -k uvicorn.workers.UvicornWorker -b 0.0.0.0:8000
```

### Environment Variables
Ensure all production environment variables are properly set, especially:
- Strong `SECRET_KEY`
- Secure database credentials
- Proper CORS origins
- Production Redis configuration

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Specify your license here]

## Acknowledgments

Built with modern Python async/await patterns and best practices for scalable API development.
