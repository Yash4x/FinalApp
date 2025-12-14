"""
Playwright E2E tests for registration and login pages.

Tests cover:
- Positive scenarios: Valid registration and login
- Negative scenarios: Validation errors, invalid credentials
"""
import pytest
from playwright.sync_api import Page, expect
import re


# Base URL for the application
BASE_URL = "http://localhost:8000"


class TestRegistrationPage:
    """E2E tests for the registration page."""
    
    def test_registration_page_loads(self, page: Page):
        """Test that the registration page loads successfully."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Check page title
        expect(page).to_have_title(re.compile("Register"))
        
        # Check heading
        expect(page.locator("h1")).to_have_text("Create Account")
        
        # Check all form fields are present
        expect(page.locator("#username")).to_be_visible()
        expect(page.locator("#email")).to_be_visible()
        expect(page.locator("#password")).to_be_visible()
        expect(page.locator("#confirmPassword")).to_be_visible()
        expect(page.locator('button[type="submit"]')).to_be_visible()
    
    def test_registration_with_valid_data(self, page: Page):
        """Positive test: Register with valid data."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Generate unique username and email
        import time
        timestamp = str(int(time.time()))
        username = f"testuser{timestamp}"
        email = f"test{timestamp}@example.com"
        password = "ValidPassword123"
        
        # Fill in the form
        page.fill("#username", username)
        page.fill("#email", email)
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        
        # Submit the form
        page.click('button[type="submit"]')
        
        # Wait for success message
        success_message = page.locator(".message.success")
        expect(success_message).to_be_visible(timeout=5000)
        expect(success_message).to_contain_text("Account created successfully")
        
        # Should redirect to login page
        page.wait_for_url(f"{BASE_URL}/login.html", timeout=10000)
    
    def test_registration_short_password_shows_error(self, page: Page):
        """Negative test: Short password triggers front-end validation."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Fill form with short password
        page.fill("#username", "testuser")
        page.fill("#email", "test@example.com")
        page.fill("#password", "short")
        page.fill("#confirmPassword", "short")
        
        # Submit the form
        page.click('button[type="submit"]')
        
        # Check that error message is shown
        error_message = page.locator("#passwordError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("at least 8 characters")
        
        # Overall error message should be shown
        general_error = page.locator(".message.error")
        expect(general_error).to_be_visible()
        expect(general_error).to_contain_text("fix the errors")
    
    def test_registration_invalid_email_shows_error(self, page: Page):
        """Negative test: Invalid email format triggers validation."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Fill form with invalid email
        page.fill("#username", "testuser")
        page.fill("#email", "not-an-email")
        
        # Trigger blur event to show validation
        page.locator("#email").blur()
        
        # Check that error message is shown
        error_message = page.locator("#emailError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("valid email")
    
    def test_registration_password_mismatch_shows_error(self, page: Page):
        """Negative test: Password mismatch triggers validation."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Fill form with mismatched passwords
        page.fill("#username", "testuser")
        page.fill("#email", "test@example.com")
        page.fill("#password", "Password123")
        page.fill("#confirmPassword", "DifferentPassword123")
        
        # Submit the form
        page.click('button[type="submit"]')
        
        # Check that error message is shown
        error_message = page.locator("#confirmPasswordError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("do not match")
    
    def test_registration_short_username_shows_error(self, page: Page):
        """Negative test: Short username triggers validation."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Fill form with short username
        page.fill("#username", "ab")
        
        # Trigger blur event
        page.locator("#username").blur()
        
        # Check that error message is shown
        error_message = page.locator("#usernameError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("at least 3 characters")
    
    def test_registration_password_requirements_validation(self, page: Page):
        """Test real-time password requirements validation."""
        page.goto(f"{BASE_URL}/register.html")
        
        password_field = page.locator("#password")
        req_length = page.locator("#req-length")
        req_letter = page.locator("#req-letter")
        req_number = page.locator("#req-number")
        
        # Initially all requirements should be invalid
        expect(req_length).to_have_class(re.compile("invalid"))
        expect(req_letter).to_have_class(re.compile("invalid"))
        expect(req_number).to_have_class(re.compile("invalid"))
        
        # Type password that meets all requirements
        password_field.fill("ValidPass123")
        
        # All requirements should now be valid
        expect(req_length).to_have_class(re.compile("valid"))
        expect(req_letter).to_have_class(re.compile("valid"))
        expect(req_number).to_have_class(re.compile("valid"))
    
    def test_registration_duplicate_username_shows_server_error(self, page: Page):
        """Negative test: Duplicate username returns 400 from server."""
        # First, create a user
        import time
        timestamp = str(int(time.time()))
        username = f"duplicate{timestamp}"
        email = f"first{timestamp}@example.com"
        password = "Password123"
        
        page.goto(f"{BASE_URL}/register.html")
        page.fill("#username", username)
        page.fill("#email", email)
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        page.click('button[type="submit"]')
        
        # Wait for redirect
        page.wait_for_url(f"{BASE_URL}/login.html", timeout=10000)
        
        # Try to register with same username but different email
        page.goto(f"{BASE_URL}/register.html")
        page.fill("#username", username)  # Same username
        page.fill("#email", f"second{timestamp}@example.com")  # Different email
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        page.click('button[type="submit"]')
        
        # Should show error message from server
        error_message = page.locator(".message.error")
        expect(error_message).to_be_visible(timeout=5000)
        expect(error_message).to_contain_text("already exists")
    
    def test_registration_link_to_login_works(self, page: Page):
        """Test that the 'Login here' link navigates to login page."""
        page.goto(f"{BASE_URL}/register.html")
        
        # Click the login link
        page.click('a[href="/login.html"]')
        
        # Should navigate to login page
        expect(page).to_have_url(f"{BASE_URL}/login.html")


class TestLoginPage:
    """E2E tests for the login page."""
    
    def test_login_page_loads(self, page: Page):
        """Test that the login page loads successfully."""
        page.goto(f"{BASE_URL}/login.html")
        
        # Check page title
        expect(page).to_have_title(re.compile("Login"))
        
        # Check heading
        expect(page.locator("h1")).to_have_text("Welcome Back")
        
        # Check all form fields are present
        expect(page.locator("#username")).to_be_visible()
        expect(page.locator("#password")).to_be_visible()
        expect(page.locator('button[type="submit"]')).to_be_visible()
    
    def test_login_with_valid_credentials(self, page: Page):
        """Positive test: Login with correct credentials."""
        # First, create a test user
        import time
        timestamp = str(int(time.time()))
        username = f"loginuser{timestamp}"
        email = f"login{timestamp}@example.com"
        password = "LoginPassword123"
        
        # Register the user
        page.goto(f"{BASE_URL}/register.html")
        page.fill("#username", username)
        page.fill("#email", email)
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        page.click('button[type="submit"]')
        page.wait_for_url(f"{BASE_URL}/login.html", timeout=10000)
        
        # Now test login
        page.goto(f"{BASE_URL}/login.html")
        page.fill("#username", username)
        page.fill("#password", password)
        page.click('button[type="submit"]')
        
        # Wait for success message
        success_message = page.locator(".message.success")
        expect(success_message).to_be_visible(timeout=5000)
        expect(success_message).to_contain_text("Login successful")
        
        # Should redirect to app
        page.wait_for_url(f"{BASE_URL}/app", timeout=10000)
        
        # Verify token is stored in localStorage
        token = page.evaluate("() => localStorage.getItem('token')")
        assert token is not None, "JWT token should be stored in localStorage"
    
    def test_login_with_wrong_password(self, page: Page):
        """Negative test: Login with wrong password returns 401."""
        # First, create a test user
        import time
        timestamp = str(int(time.time()))
        username = f"wrongpass{timestamp}"
        email = f"wrongpass{timestamp}@example.com"
        password = "CorrectPassword123"
        
        # Register the user
        page.goto(f"{BASE_URL}/register.html")
        page.fill("#username", username)
        page.fill("#email", email)
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        page.click('button[type="submit"]')
        page.wait_for_url(f"{BASE_URL}/login.html", timeout=10000)
        
        # Try to login with wrong password
        page.goto(f"{BASE_URL}/login.html")
        page.fill("#username", username)
        page.fill("#password", "WrongPassword123")
        page.click('button[type="submit"]')
        
        # Should show error message
        error_message = page.locator(".message.error")
        expect(error_message).to_be_visible(timeout=5000)
        expect(error_message).to_contain_text("Invalid username or password")
        
        # Should NOT redirect
        expect(page).to_have_url(f"{BASE_URL}/login.html")
    
    def test_login_with_nonexistent_user(self, page: Page):
        """Negative test: Login with non-existent username."""
        page.goto(f"{BASE_URL}/login.html")
        
        # Try to login with non-existent user
        page.fill("#username", "nonexistentuser99999")
        page.fill("#password", "SomePassword123")
        page.click('button[type="submit"]')
        
        # Should show error message
        error_message = page.locator(".message.error")
        expect(error_message).to_be_visible(timeout=5000)
        expect(error_message).to_contain_text("Invalid username or password")
    
    def test_login_empty_username_shows_error(self, page: Page):
        """Negative test: Empty username triggers validation."""
        page.goto(f"{BASE_URL}/login.html")
        
        # Fill only password
        page.fill("#password", "SomePassword123")
        
        # Submit the form
        page.click('button[type="submit"]')
        
        # Check that error message is shown
        error_message = page.locator("#usernameError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("required")
    
    def test_login_empty_password_shows_error(self, page: Page):
        """Negative test: Empty password triggers validation."""
        page.goto(f"{BASE_URL}/login.html")
        
        # Fill only username
        page.fill("#username", "testuser")
        
        # Submit the form
        page.click('button[type="submit"]')
        
        # Check that error message is shown
        error_message = page.locator("#passwordError")
        expect(error_message).to_be_visible()
        expect(error_message).to_contain_text("required")
    
    def test_login_link_to_register_works(self, page: Page):
        """Test that the 'Register here' link navigates to register page."""
        page.goto(f"{BASE_URL}/login.html")
        
        # Click the register link
        page.click('a[href="/register.html"]')
        
        # Should navigate to register page
        expect(page).to_have_url(f"{BASE_URL}/register.html")
    
    def test_login_already_logged_in_redirects(self, page: Page):
        """Test that already logged-in users are redirected."""
        # Set a fake token in localStorage
        page.goto(f"{BASE_URL}/login.html")
        page.evaluate("() => localStorage.setItem('token', 'fake-jwt-token')")
        
        # Reload the page
        page.reload()
        
        # Should show message and redirect
        success_message = page.locator(".message.success")
        expect(success_message).to_be_visible(timeout=2000)
        expect(success_message).to_contain_text("already logged in")
        
        # Should redirect to app
        page.wait_for_url(f"{BASE_URL}/app", timeout=5000)


class TestLoginRegistrationWorkflow:
    """E2E tests for complete registration and login workflow."""
    
    def test_complete_registration_and_login_workflow(self, page: Page):
        """Test complete flow: register → login → access app."""
        import time
        timestamp = str(int(time.time()))
        username = f"workflow{timestamp}"
        email = f"workflow{timestamp}@example.com"
        password = "WorkflowPassword123"
        
        # Step 1: Register
        page.goto(f"{BASE_URL}/register.html")
        page.fill("#username", username)
        page.fill("#email", email)
        page.fill("#password", password)
        page.fill("#confirmPassword", password)
        page.click('button[type="submit"]')
        
        # Wait for success and redirect to login
        page.wait_for_url(f"{BASE_URL}/login.html", timeout=10000)
        
        # Step 2: Login
        page.fill("#username", username)
        page.fill("#password", password)
        page.click('button[type="submit"]')
        
        # Wait for redirect to app
        page.wait_for_url(f"{BASE_URL}/app", timeout=10000)
        
        # Step 3: Verify we're in the app and token is stored
        token = page.evaluate("() => localStorage.getItem('token')")
        assert token is not None, "JWT token should be stored"
        
        stored_username = page.evaluate("() => localStorage.getItem('username')")
        assert stored_username == username, "Username should be stored"
