"""Integration tests for BREAD (Browse, Read, Edit, Add, Delete) operations on calculations."""
import pytest
from fastapi.testclient import TestClient
from src.main import app
from src.database import get_db, Base
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models import User
from src.calculation_model import Calculation
from src.security import hash_password

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test_bread.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing."""
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(autouse=True)
def setup_database():
    """Create tables before each test and drop after."""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def test_user():
    """Create a test user and return credentials."""
    db = TestingSessionLocal()
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=hash_password("testpass123")
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    db.close()
    return {"username": "testuser", "password": "testpass123", "id": user.id}


@pytest.fixture
def auth_token(test_user):
    """Get authentication token for test user."""
    response = client.post(
        "/login",
        json={"username": test_user["username"], "password": test_user["password"]}
    )
    assert response.status_code == 200
    return response.json()["access_token"]


@pytest.fixture
def auth_headers(auth_token):
    """Return authorization headers with token."""
    return {"Authorization": f"Bearer {auth_token}"}


class TestAddCalculation:
    """Test Add operation (POST /calculations)."""
    
    def test_add_calculation_success(self, auth_headers):
        """Test creating a new calculation."""
        response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 10, "operand2": 5},
            headers=auth_headers
        )
        assert response.status_code == 201
        data = response.json()
        assert data["operation"] == "add"
        assert data["operand1"] == 10
        assert data["operand2"] == 5
        assert data["result"] == 15
        assert "id" in data
        assert "created_at" in data
    
    def test_add_calculation_all_operations(self, auth_headers):
        """Test all calculator operations."""
        operations = [
            ("add", 10, 5, 15),
            ("subtract", 10, 5, 5),
            ("multiply", 10, 5, 50),
            ("divide", 10, 5, 2)
        ]
        
        for operation, a, b, expected in operations:
            response = client.post(
                "/calculations",
                json={"operation": operation, "operand1": a, "operand2": b},
                headers=auth_headers
            )
            assert response.status_code == 201
            assert response.json()["result"] == expected
    
    def test_add_calculation_invalid_operation(self, auth_headers):
        """Test creating calculation with invalid operation."""
        response = client.post(
            "/calculations",
            json={"operation": "invalid", "operand1": 2, "operand2": 3},
            headers=auth_headers
        )
        assert response.status_code == 400
        assert "Invalid operation" in response.json()["detail"]
    
    def test_add_calculation_division_by_zero(self, auth_headers):
        """Test division by zero error."""
        response = client.post(
            "/calculations",
            json={"operation": "divide", "operand1": 10, "operand2": 0},
            headers=auth_headers
        )
        assert response.status_code == 400
        assert "divide by zero" in response.json()["detail"].lower()
    
    def test_add_calculation_unauthorized(self):
        """Test creating calculation without authentication."""
        response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 10, "operand2": 5}
        )
        assert response.status_code == 401


class TestBrowseCalculations:
    """Test Browse operation (GET /calculations)."""
    
    def test_browse_empty_calculations(self, auth_headers):
        """Test browsing when no calculations exist."""
        response = client.get("/calculations", headers=auth_headers)
        assert response.status_code == 200
        assert response.json() == []
    
    def test_browse_multiple_calculations(self, auth_headers):
        """Test browsing multiple calculations."""
        # Create 3 calculations
        for i in range(3):
            client.post(
                "/calculations",
                json={"operation": "add", "operand1": i, "operand2": 1},
                headers=auth_headers
            )
        
        response = client.get("/calculations", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 3
        # Verify all calculations are present
        operands = [calc["operand1"] for calc in data]
        assert set(operands) == {0.0, 1.0, 2.0}
    
    def test_browse_pagination(self, auth_headers):
        """Test pagination parameters."""
        # Create 5 calculations
        for i in range(5):
            client.post(
                "/calculations",
                json={"operation": "add", "operand1": i, "operand2": 1},
                headers=auth_headers
            )
        
        # Test limit
        response = client.get("/calculations?limit=3", headers=auth_headers)
        assert response.status_code == 200
        assert len(response.json()) == 3
        
        # Test skip
        response = client.get("/calculations?skip=2&limit=2", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
    
    def test_browse_calculations_user_isolation(self, test_user, auth_headers):
        """Test that users only see their own calculations."""
        # Create calculation for first user
        client.post(
            "/calculations",
            json={"operation": "add", "operand1": 10, "operand2": 5},
            headers=auth_headers
        )
        
        # Create second user
        client.post(
            "/users",
            json={"username": "user2", "email": "user2@example.com", "password": "password123"}
        )
        login_response = client.post(
            "/login",
            json={"username": "user2", "password": "password123"}
        )
        user2_token = login_response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Second user should see no calculations
        response = client.get("/calculations", headers=user2_headers)
        assert response.status_code == 200
        assert len(response.json()) == 0
    
    def test_browse_calculations_unauthorized(self):
        """Test browsing without authentication."""
        response = client.get("/calculations")
        assert response.status_code == 401


class TestReadCalculation:
    """Test Read operation (GET /calculations/{id})."""
    
    def test_read_calculation_success(self, auth_headers):
        """Test reading a specific calculation."""
        # Create a calculation
        create_response = client.post(
            "/calculations",
            json={"operation": "multiply", "operand1": 6, "operand2": 7},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Read the calculation
        response = client.get(f"/calculations/{calc_id}", headers=auth_headers)
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == calc_id
        assert data["operation"] == "multiply"
        assert data["operand1"] == 6
        assert data["operand2"] == 7
        assert data["result"] == 42
    
    def test_read_calculation_not_found(self, auth_headers):
        """Test reading non-existent calculation."""
        response = client.get("/calculations/99999", headers=auth_headers)
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_read_calculation_wrong_user(self, auth_headers):
        """Test reading another user's calculation."""
        # Create calculation for first user
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Create second user
        client.post(
            "/users",
            json={"username": "user2", "email": "user2@example.com", "password": "password123"}
        )
        login_response = client.post(
            "/login",
            json={"username": "user2", "password": "password123"}
        )
        user2_token = login_response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Second user tries to read first user's calculation
        response = client.get(f"/calculations/{calc_id}", headers=user2_headers)
        assert response.status_code == 404
    
    def test_read_calculation_unauthorized(self):
        """Test reading without authentication."""
        response = client.get("/calculations/1")
        assert response.status_code == 401


class TestEditCalculation:
    """Test Edit operation (PUT /calculations/{id})."""
    
    def test_edit_calculation_success(self, auth_headers):
        """Test updating a calculation."""
        # Create a calculation
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Update the calculation
        response = client.put(
            f"/calculations/{calc_id}",
            json={"operation": "multiply", "operand1": 10, "operand2": 4},
            headers=auth_headers
        )
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == calc_id
        assert data["operation"] == "multiply"
        assert data["operand1"] == 10
        assert data["operand2"] == 4
        assert data["result"] == 40
    
    def test_edit_calculation_not_found(self, auth_headers):
        """Test updating non-existent calculation."""
        response = client.put(
            "/calculations/99999",
            json={"operation": "add", "operand1": 1, "operand2": 1},
            headers=auth_headers
        )
        assert response.status_code == 404
    
    def test_edit_calculation_invalid_operation(self, auth_headers):
        """Test updating with invalid operation."""
        # Create a calculation
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Try to update with invalid operation
        response = client.put(
            f"/calculations/{calc_id}",
            json={"operation": "invalid", "operand1": 10, "operand2": 3},
            headers=auth_headers
        )
        assert response.status_code == 400
        assert "Invalid operation" in response.json()["detail"]
    
    def test_edit_calculation_division_by_zero(self, auth_headers):
        """Test updating with division by zero."""
        # Create a calculation
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Try to update with division by zero
        response = client.put(
            f"/calculations/{calc_id}",
            json={"operation": "divide", "operand1": 10, "operand2": 0},
            headers=auth_headers
        )
        assert response.status_code == 400
        assert "divide by zero" in response.json()["detail"].lower()
    
    def test_edit_calculation_wrong_user(self, auth_headers):
        """Test updating another user's calculation."""
        # Create calculation for first user
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Create second user
        client.post(
            "/users",
            json={"username": "user2", "email": "user2@example.com", "password": "password123"}
        )
        login_response = client.post(
            "/login",
            json={"username": "user2", "password": "password123"}
        )
        user2_token = login_response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Second user tries to update first user's calculation
        response = client.put(
            f"/calculations/{calc_id}",
            json={"operation": "subtract", "operand1": 10, "operand2": 5},
            headers=user2_headers
        )
        assert response.status_code == 404
    
    def test_edit_calculation_unauthorized(self):
        """Test updating without authentication."""
        response = client.put(
            "/calculations/1",
            json={"operation": "add", "operand1": 1, "operand2": 1}
        )
        assert response.status_code == 401


class TestDeleteCalculation:
    """Test Delete operation (DELETE /calculations/{id})."""
    
    def test_delete_calculation_success(self, auth_headers):
        """Test deleting a calculation."""
        # Create a calculation
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Delete the calculation
        response = client.delete(f"/calculations/{calc_id}", headers=auth_headers)
        assert response.status_code == 204
        
        # Verify it's gone
        get_response = client.get(f"/calculations/{calc_id}", headers=auth_headers)
        assert get_response.status_code == 404
    
    def test_delete_calculation_not_found(self, auth_headers):
        """Test deleting non-existent calculation."""
        response = client.delete("/calculations/99999", headers=auth_headers)
        assert response.status_code == 404
    
    def test_delete_calculation_wrong_user(self, auth_headers):
        """Test deleting another user's calculation."""
        # Create calculation for first user
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 5, "operand2": 3},
            headers=auth_headers
        )
        calc_id = create_response.json()["id"]
        
        # Create second user
        client.post(
            "/users",
            json={"username": "user2", "email": "user2@example.com", "password": "password123"}
        )
        login_response = client.post(
            "/login",
            json={"username": "user2", "password": "password123"}
        )
        user2_token = login_response.json()["access_token"]
        user2_headers = {"Authorization": f"Bearer {user2_token}"}
        
        # Second user tries to delete first user's calculation
        response = client.delete(f"/calculations/{calc_id}", headers=user2_headers)
        assert response.status_code == 404
        
        # Verify original user can still see it
        get_response = client.get(f"/calculations/{calc_id}", headers=auth_headers)
        assert get_response.status_code == 200
    
    def test_delete_calculation_unauthorized(self):
        """Test deleting without authentication."""
        response = client.delete("/calculations/1")
        assert response.status_code == 401


class TestBREADWorkflow:
    """Test complete BREAD workflow."""
    
    def test_complete_crud_workflow(self, auth_headers):
        """Test creating, reading, updating, and deleting a calculation."""
        # Add (Create)
        create_response = client.post(
            "/calculations",
            json={"operation": "add", "operand1": 10, "operand2": 5},
            headers=auth_headers
        )
        assert create_response.status_code == 201
        calc_id = create_response.json()["id"]
        assert create_response.json()["result"] == 15
        
        # Browse (List)
        browse_response = client.get("/calculations", headers=auth_headers)
        assert browse_response.status_code == 200
        assert len(browse_response.json()) == 1
        
        # Read (Get by ID)
        read_response = client.get(f"/calculations/{calc_id}", headers=auth_headers)
        assert read_response.status_code == 200
        assert read_response.json()["operation"] == "add"
        
        # Edit (Update)
        edit_response = client.put(
            f"/calculations/{calc_id}",
            json={"operation": "multiply", "operand1": 10, "operand2": 5},
            headers=auth_headers
        )
        assert edit_response.status_code == 200
        assert edit_response.json()["result"] == 50
        
        # Verify update
        read_response = client.get(f"/calculations/{calc_id}", headers=auth_headers)
        assert read_response.status_code == 200
        assert read_response.json()["operation"] == "multiply"
        assert read_response.json()["result"] == 50
        
        # Delete
        delete_response = client.delete(f"/calculations/{calc_id}", headers=auth_headers)
        assert delete_response.status_code == 204
        
        # Verify deletion
        browse_response = client.get("/calculations", headers=auth_headers)
        assert browse_response.status_code == 200
        assert len(browse_response.json()) == 0
