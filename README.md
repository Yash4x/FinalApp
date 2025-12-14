# Calculator API with User Authentication

**Module 15: Additional Calculation Types - Power & Modulo Operations**

A production-ready FastAPI calculator application with user authentication, JWT tokens, full BREAD operations on calculations, comprehensive front-end interface, extensive E2E testing, and **NEW: power (exponentiation) and modulo operations**.

## 🚀 Features

### NEW: Additional Calculation Types (Module 15)
- ✅ **Power (Exponentiation)**: Calculate a^b using the `^` operator
  - Supports positive and negative exponents
  - Handles decimal bases and exponents
  - Real-world applications: compound interest, scientific calculations
  - Example: 2^8 = 256, 1.05^2 = 1.1025
- ✅ **Modulo**: Calculate a % b (remainder after division)
  - Division by zero protection with validation
  - Supports negative numbers (Python modulo behavior)
  - Real-world applications: checking even/odd, clock arithmetic
  - Example: 17 % 5 = 2, 42 % 2 = 0
- ✅ **Complete Test Coverage**
  - 24 unit/integration tests for power and modulo operations
  - 12 E2E tests for UI interaction with new operations
  - Edge case testing (negative numbers, decimals, zero handling)
  - Real-world scenario validation
- ✅ **Full UI Integration**
  - Power and modulo options in calculation dropdowns
  - Proper mathematical symbols (^ for power, % for modulo)
  - Client-side validation for modulo by zero
  - Seamless integration with existing BREAD operations

### BREAD Operations Interface (Module 14)
- ✅ **Full-featured calculations management page** at `/calculations.html`
  - **Browse**: Dynamic table displaying all user calculations with timestamps
  - **Read**: View calculation details in edit modal
  - **Edit**: Update calculations with recalculation of results
  - **Add**: Create new calculations with all operations (add, subtract, multiply, divide)
  - **Delete**: Remove calculations with confirmation dialog
- ✅ **Real-time UI updates** after every operation
- ✅ **Client-side validation** (division by zero, numeric inputs)
- ✅ **Comprehensive E2E testing** with Playwright
  - 24 E2E tests for BREAD operations
  - Positive scenarios (successful operations)
  - Negative scenarios (error handling, validation)
  - Multi-user isolation testing
- ✅ **User authentication integration**
  - JWT token-based authorization for all operations
  - Auto-redirect on session expiration
  - User-specific calculation isolation

### Front-End Pages (Module 13)
- ✅ Registration page with client-side validation at `/register.html`
  - Email format validation
  - Password strength requirements (minimum 8 characters, letter + number)
  - Password confirmation matching
  - Real-time validation feedback
- ✅ Login page with JWT management at `/login.html`
  - Form validation
  - JWT token storage in localStorage
  - Automatic redirect on successful login
  - Error handling for invalid credentials
- ✅ End-to-End testing with Playwright
  - 18 comprehensive E2E tests covering positive and negative scenarios
  - Automated browser testing for registration and login flows
  - Validation testing for all form fields
  - Complete workflow testing (register → login → app access)

### User Management (Module 12)
- ✅ User registration with email validation (POST /users)
- ✅ User login with JWT authentication (POST /login)
- ✅ Secure password hashing with bcrypt
- ✅ User profile management (GET /me)
- ✅ Session tracking with JWT tokens

### Calculation BREAD Operations API (Module 12)
- ✅ **Browse** (GET /calculations): List all user calculations with pagination
- ✅ **Read** (GET /calculations/{id}): Retrieve specific calculation by ID
- ✅ **Edit** (PUT /calculations/{id}): Update existing calculation with recalculation
- ✅ **Add** (POST /calculations): Create new calculation with operation validation
- ✅ **Delete** (DELETE /calculations/{id}): Remove specific calculation with authorization check

### Calculator Operations (Module 11-15)
- **Addition**: Add two numbers (+)
- **Subtraction**: Subtract two numbers (-)
- **Multiplication**: Multiply two numbers (×)
- **Division**: Divide two numbers (÷) with zero-division protection
- **Power** (NEW): Exponentiation (a^b) with support for fractional exponents
- **Modulo** (NEW): Remainder after division (a % b) with zero-divisor validation
- Factory pattern implementation with `OperationType` enum
- Pydantic validation schemas with field validators

### Advanced Features
- Per-user calculation isolation (users only see their own data)
- Automatic calculation history tracking
- Real-time calculation result computation
- Support for decimal and negative numbers
- Comprehensive error handling and user feedback
- JWT token-based authentication (30-minute expiration)
- OpenAPI/Swagger documentation at /docs
- PostgreSQL database with SQLAlchemy ORM relationships
- Docker containerization with multi-container setup
- CI/CD pipeline with GitHub Actions
- Comprehensive test suite (90+ tests)

## 📋 Requirements

- Python 3.11+
- PostgreSQL 15+
- Docker & Docker Compose (optional, for containerized deployment)

## 🏁 Quick Start

### Using Docker (Recommended)

```bash
# Start the application
docker-compose up --build

# Application will be available at:
# - API: http://localhost:8000
# - Interactive docs: http://localhost:8000/docs
# - Alternative docs: http://localhost:8000/redoc
# - Calculator Web Interface: http://localhost:8000/app
# - Registration Page: http://localhost:8000/register.html (Module 13)
# - Login Page: http://localhost:8000/login.html (Module 13)
# - Calculations Manager: http://localhost:8000/calculations.html (Module 14)
```

### Front-End Pages

Visit these pages in your browser:

1. **Registration Page**: http://localhost:8000/register.html (Module 13)
   - Create a new account with email and password
   - Client-side validation for email format, password strength
   - Automatic redirect to login page on success

2. **Login Page**: http://localhost:8000/login.html (Module 13)
   - Login with username and password
   - JWT token automatically stored in browser
   - Redirect to calculator app on successful login

3. **Calculator App**: http://localhost:8000/app
   - Full-featured calculator interface
   - Requires authentication (redirects to login if not logged in)

4. **Calculations Manager**: http://localhost:8000/calculations.html (Module 14)
   - **Browse**: View all your calculations in a table
   - **Add**: Create new calculations with any operation
   - **Edit**: Update existing calculations
   - **Delete**: Remove calculations with confirmation
   - Real-time updates and validation
   - Requires authentication

### Manual Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your database credentials

# Run the application
uvicorn src.main:app --reload
```

## 🔐 API Usage Examples

### Authentication Flow

#### 1. Register a User

```bash
curl -X POST http://localhost:8000/users \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "securepass123"
  }'
```

Response:
```json
{
  "message": "User created successfully",
  "user": {
    "id": 1,
    "username": "john",
    "email": "john@example.com"
  }
}
```

#### 2. Login to Get JWT Token

```bash
curl -X POST http://localhost:8000/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "password": "securepass123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### BREAD Operations on Calculations

All calculation endpoints require authentication via JWT token.

#### Add - Create New Calculation (POST /calculations)

```bash
curl -X POST http://localhost:8000/calculations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "operation": "add",
    "operand1": 10,
    "operand2": 5
  }'
```

Response:
```json
{
  "id": 1,
  "operation": "add",
  "operand1": 10.0,
  "operand2": 5.0,
  "result": 15.0,
  "created_at": "2025-12-14T10:30:00"
}
```

#### Browse - List All Calculations (GET /calculations)

```bash
# Get all calculations
curl http://localhost:8000/calculations \
  -H "Authorization: Bearer YOUR_TOKEN"

# With pagination
curl "http://localhost:8000/calculations?skip=0&limit=10" \
  -H "Authorization: Bearer YOUR_TOKEN"
```

Response:
```json
[
  {
    "id": 3,
    "operation": "multiply",
    "operand1": 6.0,
    "operand2": 7.0,
    "result": 42.0,
    "created_at": "2025-12-14T10:32:00"
  },
  {
    "id": 2,
    "operation": "subtract",
    "operand1": 10.0,
    "operand2": 4.0,
    "result": 6.0,
    "created_at": "2025-12-14T10:31:00"
  }
]
```

#### Read - Get Specific Calculation (GET /calculations/{id})

```bash
curl http://localhost:8000/calculations/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

Response:
```json
{
  "id": 1,
  "operation": "add",
  "operand1": 10.0,
  "operand2": 5.0,
  "result": 15.0,
  "created_at": "2025-12-14T10:30:00"
}
```

#### Edit - Update Calculation (PUT /calculations/{id})

```bash
curl -X PUT http://localhost:8000/calculations/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{
    "operation": "multiply",
    "operand1": 10,
    "operand2": 5
  }'
```

Response:
```json
{
  "id": 1,
  "operation": "multiply",
  "operand1": 10.0,
  "operand2": 5.0,
  "result": 50.0,
  "created_at": "2025-12-14T10:30:00"
}
```

#### Delete - Remove Calculation (DELETE /calculations/{id})

```bash
curl -X DELETE http://localhost:8000/calculations/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```

Response: `204 No Content`

### Supported Operations

All calculation endpoints support these operations:
- `add`: Addition (a + b)
- `subtract`: Subtraction (a - b)
- `multiply`: Multiplication (a × b)
- `divide`: Division (a ÷ b, with zero-division protection)

### Error Handling Examples

```bash
# Invalid operation
curl -X POST http://localhost:8000/calculations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"operation": "power", "operand1": 2, "operand2": 3}'
# Response: 400 Bad Request - "Invalid operation: power"

# Division by zero
curl -X POST http://localhost:8000/calculations \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"operation": "divide", "operand1": 10, "operand2": 0}'
# Response: 400 Bad Request - "Cannot divide by zero"

# Unauthorized access
curl http://localhost:8000/calculations
# Response: 401 Unauthorized

# Not found
curl http://localhost:8000/calculations/99999 \
  -H "Authorization: Bearer YOUR_TOKEN"
# Response: 404 Not Found - "Calculation not found"
```

### Legacy Calculator Endpoints

For backward compatibility, these endpoints are still available:

```bash
# Legacy: POST /calculator (use POST /calculations instead)
curl -X POST http://localhost:8000/calculator \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"operation": "add", "operand1": 5, "operand2": 3}'

# Legacy: GET /calculator/history (use GET /calculations instead)
curl http://localhost:8000/calculator/history \
  -H "Authorization: Bearer YOUR_TOKEN"
```

## 📚 API Endpoints Reference

### Authentication Endpoints
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/users` | Register new user | No |
| POST | `/login` | Login and get JWT token | No |
| GET | `/me` | Get current user profile | Yes |
| GET | `/users` | List all users (paginated) | No |
| GET | `/users/{id}` | Get specific user | No |
| DELETE | `/users/{id}` | Delete user | No |

### Calculation BREAD Endpoints (Module 12)
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/calculations` | **Add** - Create new calculation | Yes |
| GET | `/calculations` | **Browse** - List all calculations | Yes |
| GET | `/calculations/{id}` | **Read** - Get specific calculation | Yes |
| PUT | `/calculations/{id}` | **Edit** - Update calculation | Yes |
| DELETE | `/calculations/{id}` | **Delete** - Remove calculation | Yes |

### Legacy Endpoints (Backward Compatibility)
| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/calculator` | Perform calculation (legacy) | Yes |
| GET | `/calculator/history` | Get calculation history (legacy) | Yes |
| DELETE | `/calculator/history` | Clear all history (legacy) | Yes |

## 🧪 Running Tests

### Run All Tests

```bash
# Using Docker
docker-compose exec web pytest -v

# Locally
pytest -v
```

### Run Specific Test Suites

```bash
# Module 14: BREAD E2E tests with Playwright (24 tests)
docker-compose exec web pytest tests/test_e2e_bread_calculations.py -v

# Module 13: Authentication E2E Playwright tests (18 tests)
docker-compose exec web pytest tests/test_e2e_playwright.py -v

# Module 12: BREAD operations tests (25 tests)
docker-compose exec web pytest tests/test_bread_operations.py -v

# User management integration tests (14 tests)
docker-compose exec web pytest tests/test_integration.py -v

# Calculator integration tests (19 tests)
docker-compose exec web pytest tests/test_calculator_integration.py -v

# Module 11: Factory pattern tests (16 tests)
docker-compose exec web pytest tests/test_calculator_factory.py -v

# Unit tests (16 tests)
docker-compose exec web pytest tests/test_unit.py -v
```

### End-to-End Testing

#### Module 14: BREAD Operations E2E Tests (24 tests)

Comprehensive testing of the calculations manager interface:

**Browse Tests** (3 tests):
- Calculations page loads with all elements
- Empty state displays when no calculations exist
- Calculations table displays correctly after adding

**Add Tests** (8 tests):
- Valid addition calculation
- Valid subtraction calculation
- Valid multiplication calculation
- Valid division calculation
- Decimal numbers handling
- Negative numbers handling
- Division by zero client-side validation
- Unauthorized access redirect

**Read Tests** (2 tests):
- Opening edit modal with calculation data
- Handling nonexistent calculations (404)

**Edit Tests** (4 tests):
- Valid calculation updates
- Changing operation type
- Division by zero validation
- Modal close without saving

**Delete Tests** (4 tests):
- Confirmed deletion
- Canceled deletion
- Multiple deletions
- Nonexistent calculation handling

**Workflow Tests** (3 tests):
- Complete BREAD cycle (Add → Browse → Read → Edit → Delete)
- Unauthorized access redirection
- Multi-user calculation isolation

To run Module 14 E2E tests:
```bash
docker-compose exec web pytest tests/test_e2e_bread_calculations.py -v
```

#### Module 13: Authentication E2E Tests (18 tests)

Testing of registration and login pages:

**Registration Page Tests** (9 tests):
- Page loads correctly with all form elements
- Valid registration succeeds and redirects to login
- Short password shows error message
- Invalid email format shows error
- Password mismatch shows error
- Short username shows error
- Real-time password requirements validation
- Duplicate username shows server error
- Link to login page works

**Login Page Tests** (8 tests):
- Page loads correctly with form elements
- Valid credentials login successfully and store JWT token
- Wrong password shows error message
- Nonexistent user shows error
- Empty username shows validation error
- Empty password shows validation error
- Link to register page works
- Already logged-in users redirect automatically

**Full Workflow Test** (1 test):
- Complete registration → login → app access flow with JWT verification

To run Module 13 E2E tests:
```bash
# Make sure application is running
docker-compose up

# Run E2E tests in another terminal
docker-compose exec web pytest tests/test_e2e_playwright.py -v
```

### Test Coverage

```bash
# Run tests with coverage report
docker-compose exec web pytest --cov=src --cov-report=html

# View coverage report
open htmlcov/index.html
```

### Integration Test Examples

The test suite includes comprehensive integration tests for:

**User Management**
- Registration with validation
- Login with JWT authentication
- Duplicate username/email handling
- Password hashing verification

**BREAD Operations** (Module 12)
- Creating calculations with all operations
- Browsing with pagination
- Reading specific calculations
- Updating calculations
- Deleting calculations
- User isolation (users can't access others' data)
- Authorization checks
- Error handling (invalid operations, division by zero, not found)

**Complete Workflow Test**
- Full CRUD lifecycle: Create → Browse → Read → Edit → Delete

### Manual Testing via OpenAPI

1. Start the application:
   ```bash
   docker-compose up
   ```

2. Open Swagger UI: http://localhost:8000/docs

3. Test the endpoints:
   - Click on "POST /users" to register
   - Click on "POST /login" to get a JWT token
   - Click "Authorize" button (top right)
   - Enter: `Bearer YOUR_TOKEN`
   - Now you can test all protected endpoints

4. Alternative documentation: http://localhost:8000/redoc

## 📊 Test Results

Total Tests: **132 tests** (24 BREAD E2E + 18 Auth E2E + 90 backend tests)
- ✅ 25 BREAD operation tests (Module 12)
- ✅ 19 calculator integration tests
- ✅ 18 end-to-end Playwright tests (Module 13)
- ✅ 16 factory pattern unit tests (Module 11)
- ✅ 14 user management tests
- ✅ 11 security unit tests
- ✅ 5 calculator operation tests

All tests passing! ✨

## 🏗️ Project Structure

```
.
├── src/
│   ├── __init__.py
│   ├── main.py                      # FastAPI app with BREAD endpoints (Module 12)
│   ├── database.py                  # Database configuration
│   ├── models.py                    # User SQLAlchemy model
│   ├── calculation_model.py         # Calculation SQLAlchemy model
│   ├── schemas.py                   # User Pydantic schemas
│   ├── calculator_schemas.py        # Calculation Pydantic schemas (Module 11)
│   ├── security.py                  # Password hashing utilities
│   ├── auth.py                      # JWT authentication
│   └── calculator/
│       ├── __init__.py
│       ├── operations.py            # Basic calculator operations
│       └── factory.py               # Factory pattern & OperationType enum (Module 11)
├── tests/
│   ├── __init__.py
│   ├── test_e2e_playwright.py       # End-to-end Playwright tests (Module 13) - 18 tests
│   ├── test_bread_operations.py     # BREAD integration tests (Module 12) - 25 tests
│   ├── test_calculator_integration.py # Calculator integration tests - 19 tests
│   ├── test_calculator_factory.py   # Factory pattern unit tests (Module 11) - 16 tests
│   ├── test_integration.py          # User management tests - 14 tests
│   ├── test_unit.py                 # Security unit tests - 11 tests
│   └── test_operations.py           # Calculator operation tests - 5 tests
├── static/
│   ├── index.html                   # Main calculator web interface
│   ├── register.html                # User registration page (Module 13)
│   └── login.html                   # User login page (Module 13)
├── pytest.ini                        # Pytest configuration including Playwright
│   └── index.html                   # Web interface
├── .github/
│   └── workflows/
│       └── ci-cd.yml                # CI/CD pipeline with matrix testing
├── docker-compose.yml               # Multi-container Docker setup
├── Dockerfile                       # FastAPI container
├── requirements.txt                 # Python dependencies
├── pyproject.toml                   # Project configuration
├── .env.example                     # Environment variables template
└── README.md                        # This file
```

## 🔧 Technology Stack

**Backend Framework**
- FastAPI 0.115.0 - Modern async web framework
- Uvicorn - ASGI server
- Python 3.11+

**Database**
- PostgreSQL 15 - Production database
- SQLAlchemy 2.0 - ORM with relationships
- Alembic (optional) - Database migrations

**Security**
- python-jose - JWT token generation/validation
- passlib with bcrypt - Password hashing
- OAuth2 with Bearer tokens

**Validation**
- Pydantic 2.10.0 - Data validation and schemas
- Field validators for business logic
- Enum validation for operations

**Testing**
- pytest 8.4.2 - Testing framework
- pytest-asyncio - Async test support
- pytest-cov - Coverage reporting
- TestClient - FastAPI testing utilities

**DevOps**
- Docker & Docker Compose - Containerization
- GitHub Actions - CI/CD pipeline
- Matrix testing - Python 3.11 & 3.12

## 🚀 CI/CD Pipeline

The GitHub Actions workflow runs on every push:

1. **Matrix Testing** (Python 3.11 & 3.12)
   - Sets up PostgreSQL service
   - Runs all 90 tests
   - Generates coverage report

2. **Linting & Formatting**
   - Black for code formatting
   - Flake8 for linting
   - MyPy for type checking (optional)

3. **Application Tests**
   - Integration tests with PostgreSQL
   - Validates all BREAD endpoints
   - Ensures user isolation

4. **Docker Hub Deployment** (on main branch)
   - Builds Docker image
   - Pushes to Docker Hub (conditional)
   - Tagged with commit SHA

### Viewing CI/CD Results

- Check GitHub Actions tab for test results
- All tests must pass before merge
- Coverage reports available in workflow logs

## 🐳 Docker Hub

**Repository**: [Your Docker Hub Repository]

```bash
# Pull the image
docker pull [your-username]/calculator-api:latest

# Run the container
docker run -p 8000:8000 [your-username]/calculator-api:latest
```

## 🔐 Environment Variables

Create a `.env` file (or use `.env.example` as template):

```env
# Database
DATABASE_URL=postgresql://user:password@db:5432/calculator_db

# JWT Secret (generate with: openssl rand -hex 32)
SECRET_KEY=your-secret-key-here

# Application
APP_ENV=development
```

## 📝 Module 12 Summary

This module completes the back-end logic with full BREAD operations:

✅ **User Endpoints Implemented**
- Registration (POST /users) with UserCreate schema
- Login (POST /login) with password verification
- JWT token-based session tracking

✅ **Calculation BREAD Endpoints**
- Browse (GET /calculations) - List with pagination
- Read (GET /calculations/{id}) - Get specific
- Edit (PUT /calculations/{id}) - Update existing
- Add (POST /calculations) - Create new
- Delete (DELETE /calculations/{id}) - Remove specific

✅ **Integration Tests**
- 25 comprehensive BREAD tests
- User isolation validation
- Error handling (400, 401, 404)
- Complete workflow testing

✅ **CI/CD Maintained**
- All 90 tests run automatically
- PostgreSQL service in GitHub Actions
- Docker Hub deployment on success

✅ **Documentation**
- OpenAPI/Swagger at /docs
- ReDoc at /redoc
- Comprehensive README with examples
- Manual testing instructions

## 🎯 Next Steps (Module 13)

The back-end is now complete! Module 13 will add a front-end interface to interact with these APIs.

## 📄 License

This project is for educational purposes.

```
is218-test1-Yash/
├── src/
│   ├── calculator/
│   │   ├── __init__.py
│   │   └── operations.py          # Core calculator functions
│   ├── __init__.py
│   ├── main.py                     # FastAPI application
│   ├── models.py                   # SQLAlchemy User model
│   ├── calculation_model.py        # SQLAlchemy Calculation model
│   ├── schemas.py                  # Pydantic user schemas
│   ├── calculator_schemas.py       # Pydantic calculator schemas
│   ├── database.py                 # Database configuration
│   ├── security.py                 # Password hashing
│   └── auth.py                     # JWT authentication
├── tests/
│   ├── __init__.py
│   ├── test_unit.py               # Unit tests
│   ├── test_integration.py        # User management integration tests
│   ├── test_calculator_integration.py  # Calculator integration tests
│   └── test_operations.py         # Original calculator tests
├── .github/
│   └── workflows/
│       └── ci-cd.yml              # CI/CD pipeline
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── Makefile
└── README.md
```

## 🔧 Environment Variables

Create a `.env` file with:

```env
# Database
DATABASE_URL=postgresql://user:password@localhost:5432/dbname

# JWT Configuration
SECRET_KEY=your-super-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Testing
TESTING=0  # Set to 1 for test mode
```

## 🐳 Docker Deployment

### Using Docker Compose

```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild after code changes
docker-compose up --build
```

### Manual Docker Build

```bash
# Build image
docker build -t calculator-api .

# Run container
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:pass@host/db \
  calculator-api
```

## 🚀 CI/CD Pipeline

The project includes a GitHub Actions workflow that:
1. Runs on every push and pull request
2. Sets up Python 3.11 environment
3. Installs dependencies
4. Runs PostgreSQL service for integration tests
5. Executes all tests
6. Builds Docker image
7. Pushes to Docker Hub (on main branch)

**Required GitHub Secrets:**
- `DOCKERHUB_USERNAME` - Your Docker Hub username
- `DOCKERHUB_TOKEN` - Your Docker Hub access token

## 📖 Development Guide

### Adding New Calculator Operations

1. Add function to `src/calculator/operations.py`
2. Update `src/main.py` calculate endpoint to handle new operation
3. Add tests to `tests/test_calculator_integration.py`

### Security Considerations

- JWT tokens expire after 30 minutes (configurable)
- Passwords are hashed with bcrypt
- Database passwords stored in environment variables
- HTTPS recommended for production
- SECRET_KEY must be changed in production

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `pytest`
5. Submit a pull request

## 📝 License

This project is for educational purposes as part of IS218.

## 🙋 Support

For issues or questions:
- Check the interactive docs at http://localhost:8000/docs
- Review test files for usage examples
- Open an issue on GitHub

---

**Built with**: FastAPI, SQLAlchemy, PostgreSQL, Docker, pytest
