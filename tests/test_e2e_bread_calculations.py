"""
Playwright E2E tests for BREAD (Browse, Read, Edit, Add, Delete) operations on calculations.
Tests cover both positive and negative scenarios.
"""
import pytest
import re
from playwright.sync_api import Page, expect


@pytest.fixture(scope="function")
def authenticated_page(page: Page):
    """Fixture that provides an authenticated page with a logged-in user."""
    # Register a new user with unique timestamp
    import time
    timestamp = int(time.time() * 1000)
    username = f"testuser{timestamp}"
    email = f"test{timestamp}@example.com"
    password = "Test123456"
    
    # Navigate to registration page
    page.goto("http://localhost:8000/register.html")
    
    # Fill registration form
    page.fill("#username", username)
    page.fill("#email", email)
    page.fill("#password", password)
    page.fill("#confirmPassword", password)
    
    # Submit and wait for redirect
    page.click("button[type='submit']")
    page.wait_for_url("**/login.html", timeout=5000)
    
    # Login
    page.fill("#username", username)
    page.fill("#password", password)
    page.click("button[type='submit']")
    
    # Wait for success message
    page.wait_for_selector(".message.success", timeout=5000)
    page.wait_for_url("**/app", timeout=10000)
    
    yield page
    
    # Cleanup: logout
    page.goto("http://localhost:8000/app")
    page.evaluate("localStorage.clear()")


class TestBrowseCalculations:
    """Tests for Browse operation - GET /calculations"""
    
    def test_browse_page_loads(self, authenticated_page: Page):
        """Test that calculations page loads successfully"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Check page title
        expect(authenticated_page).to_have_title(re.compile("Calculations Manager"))
        
        # Check main elements are present
        expect(authenticated_page.locator("h1")).to_contain_text("Calculations Manager")
        expect(authenticated_page.locator(".section-title").first).to_contain_text("Add New Calculation")
        expect(authenticated_page.locator(".section-title").last).to_contain_text("Browse All Calculations")
    
    def test_browse_empty_calculations_list(self, authenticated_page: Page):
        """Test browsing when there are no calculations"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Should show empty state message
        expect(authenticated_page.locator("#calculations-list")).to_contain_text("No calculations yet")
    
    def test_browse_displays_calculations_after_adding(self, authenticated_page: Page):
        """Test that browse displays calculations after adding them"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add a calculation
        authenticated_page.fill("#add-operand1", "10")
        authenticated_page.fill("#add-operand2", "5")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        
        # Wait for success message
        authenticated_page.wait_for_selector(".message.success", timeout=5000)
        
        # Check that table is displayed with the calculation
        expect(authenticated_page.locator(".calculations-table")).to_be_visible()
        expect(authenticated_page.locator(".calculations-table tbody tr")).to_have_count(1)
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("10 + 5")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("15")


class TestAddCalculation:
    """Tests for Add operation - POST /calculations"""
    
    def test_add_calculation_with_valid_data_addition(self, authenticated_page: Page):
        """POSITIVE: Test adding a valid addition calculation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "25")
        authenticated_page.fill("#add-operand2", "15")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        
        # Check success message
        expect(authenticated_page.locator(".message.success")).to_contain_text("25 + 15 = 40")
        
        # Verify calculation appears in table
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("25 + 15")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("40")
    
    def test_add_calculation_with_valid_data_subtraction(self, authenticated_page: Page):
        """POSITIVE: Test adding a valid subtraction calculation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "100")
        authenticated_page.fill("#add-operand2", "37")
        authenticated_page.select_option("#add-operation", "subtract")
        authenticated_page.click("#add-btn")
        
        expect(authenticated_page.locator(".message.success")).to_contain_text("100 - 37 = 63")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("100 - 37")
    
    def test_add_calculation_with_valid_data_multiplication(self, authenticated_page: Page):
        """POSITIVE: Test adding a valid multiplication calculation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "12")
        authenticated_page.fill("#add-operand2", "8")
        authenticated_page.select_option("#add-operation", "multiply")
        authenticated_page.click("#add-btn")
        
        expect(authenticated_page.locator(".message.success")).to_contain_text("12 × 8 = 96")
    
    def test_add_calculation_with_valid_data_division(self, authenticated_page: Page):
        """POSITIVE: Test adding a valid division calculation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "50")
        authenticated_page.fill("#add-operand2", "5")
        authenticated_page.select_option("#add-operation", "divide")
        authenticated_page.click("#add-btn")
        
        expect(authenticated_page.locator(".message.success")).to_contain_text("50 ÷ 5 = 10")
    
    def test_add_calculation_with_decimal_numbers(self, authenticated_page: Page):
        """POSITIVE: Test adding calculation with decimal numbers"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "10.5")
        authenticated_page.fill("#add-operand2", "2.5")
        authenticated_page.select_option("#add-operation", "multiply")
        authenticated_page.click("#add-btn")
        
        expect(authenticated_page.locator(".message.success")).to_be_visible()
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("10.5 × 2.5")
    
    def test_add_calculation_with_negative_numbers(self, authenticated_page: Page):
        """POSITIVE: Test adding calculation with negative numbers"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "-10")
        authenticated_page.fill("#add-operand2", "5")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        
        expect(authenticated_page.locator(".message.success")).to_contain_text("-10 + 5 = -5")
    
    def test_add_calculation_divide_by_zero_client_validation(self, authenticated_page: Page):
        """NEGATIVE: Test client-side validation for division by zero"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        authenticated_page.fill("#add-operand1", "10")
        authenticated_page.fill("#add-operand2", "0")
        authenticated_page.select_option("#add-operation", "divide")
        authenticated_page.click("#add-btn")
        
        # Should show client-side error
        expect(authenticated_page.locator(".message.error")).to_contain_text("Cannot divide by zero")
    
    def test_add_calculation_without_authentication(self, page: Page):
        """NEGATIVE: Test adding calculation without being logged in"""
        page.goto("http://localhost:8000/calculations.html")
        
        # Should redirect to login page
        page.wait_for_url("**/login.html", timeout=5000)


class TestReadCalculation:
    """Tests for Read operation - GET /calculations/{id}"""
    
    def test_read_calculation_opens_edit_modal(self, authenticated_page: Page):
        """POSITIVE: Test reading a specific calculation opens edit modal"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add a calculation first
        authenticated_page.fill("#add-operand1", "20")
        authenticated_page.fill("#add-operand2", "10")
        authenticated_page.select_option("#add-operation", "subtract")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Click edit button
        authenticated_page.click("button:has-text('Edit')")
        
        # Check modal is visible
        expect(authenticated_page.locator("#edit-modal")).to_have_class(re.compile("active"))
        expect(authenticated_page.locator(".modal-title")).to_contain_text("Edit Calculation")
        
        # Check form is populated with correct values
        expect(authenticated_page.locator("#edit-operand1")).to_have_value("20")
        expect(authenticated_page.locator("#edit-operand2")).to_have_value("10")
        expect(authenticated_page.locator("#edit-operation")).to_have_value("subtract")
    
    def test_read_nonexistent_calculation(self, authenticated_page: Page):
        """NEGATIVE: Test reading a calculation that doesn't exist"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Try to fetch nonexistent calculation directly via API
        result = authenticated_page.evaluate("""
            async () => {
                const token = localStorage.getItem('token');
                const response = await fetch('http://localhost:8000/calculations/99999', {
                    headers: { 'Authorization': `Bearer ${token}` }
                });
                return response.status;
            }
        """)
        
        assert result == 404


class TestEditCalculation:
    """Tests for Edit operation - PUT /calculations/{id}"""
    
    def test_edit_calculation_with_valid_data(self, authenticated_page: Page):
        """POSITIVE: Test editing a calculation with valid data"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add initial calculation
        authenticated_page.fill("#add-operand1", "10")
        authenticated_page.fill("#add-operand2", "5")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Open edit modal
        authenticated_page.click("button:has-text('Edit')")
        authenticated_page.wait_for_selector("#edit-modal.active", timeout=5000)
        
        # Edit the calculation
        authenticated_page.fill("#edit-operand1", "20")
        authenticated_page.fill("#edit-operand2", "8")
        authenticated_page.select_option("#edit-operation", "multiply")
        authenticated_page.click("#edit-calculation-form button[type='submit']")
        
        # Check success message
        expect(authenticated_page.locator(".message.success")).to_contain_text("20 × 8 = 160")
        
        # Verify modal is closed
        expect(authenticated_page.locator("#edit-modal")).not_to_have_class(re.compile("active"))
        
        # Verify updated calculation in table
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("20 × 8")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("160")
    
    def test_edit_calculation_change_operation(self, authenticated_page: Page):
        """POSITIVE: Test changing operation type in edit"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add calculation
        authenticated_page.fill("#add-operand1", "30")
        authenticated_page.fill("#add-operand2", "6")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Edit to change operation from add to divide
        authenticated_page.click("button:has-text('Edit')")
        authenticated_page.wait_for_selector("#edit-modal.active", timeout=5000)
        authenticated_page.select_option("#edit-operation", "divide")
        authenticated_page.click("#edit-calculation-form button[type='submit']")
        
        expect(authenticated_page.locator(".message.success")).to_contain_text("30 ÷ 6 = 5")
    
    def test_edit_calculation_divide_by_zero_validation(self, authenticated_page: Page):
        """NEGATIVE: Test edit validation for division by zero"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add calculation
        authenticated_page.fill("#add-operand1", "100")
        authenticated_page.fill("#add-operand2", "10")
        authenticated_page.select_option("#add-operation", "add")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Try to edit to divide by zero
        authenticated_page.click("button:has-text('Edit')")
        authenticated_page.wait_for_selector("#edit-modal.active", timeout=5000)
        authenticated_page.fill("#edit-operand2", "0")
        authenticated_page.select_option("#edit-operation", "divide")
        authenticated_page.click("#edit-calculation-form button[type='submit']")
        
        # Should show error
        expect(authenticated_page.locator(".message.error")).to_contain_text("Cannot divide by zero")
    
    def test_edit_calculation_close_modal(self, authenticated_page: Page):
        """Test closing edit modal without saving"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add calculation
        authenticated_page.fill("#add-operand1", "50")
        authenticated_page.fill("#add-operand2", "25")
        authenticated_page.select_option("#add-operation", "subtract")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Open and close modal
        authenticated_page.click("button:has-text('Edit')")
        authenticated_page.wait_for_selector("#edit-modal.active", timeout=5000)
        authenticated_page.click(".close-btn")
        
        # Modal should be closed
        expect(authenticated_page.locator("#edit-modal")).not_to_have_class(re.compile("active"))
        
        # Original calculation should remain unchanged
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("50 - 25")


class TestDeleteCalculation:
    """Tests for Delete operation - DELETE /calculations/{id}"""
    
    def test_delete_calculation_with_confirmation(self, authenticated_page: Page):
        """POSITIVE: Test deleting a calculation with confirmation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add calculation
        authenticated_page.fill("#add-operand1", "77")
        authenticated_page.fill("#add-operand2", "11")
        authenticated_page.select_option("#add-operation", "divide")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Accept the confirmation dialog and delete
        authenticated_page.on("dialog", lambda dialog: dialog.accept())
        authenticated_page.click("button:has-text('Delete')")
        
        # Check success message
        expect(authenticated_page.locator(".message.success")).to_contain_text("deleted successfully")
        
        # Verify calculation is removed from table
        expect(authenticated_page.locator("#calculations-list")).to_contain_text("No calculations yet")
    
    def test_delete_calculation_cancel(self, authenticated_page: Page):
        """Test canceling delete operation"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add calculation
        authenticated_page.fill("#add-operand1", "88")
        authenticated_page.fill("#add-operand2", "22")
        authenticated_page.select_option("#add-operation", "multiply")
        authenticated_page.click("#add-btn")
        authenticated_page.wait_for_selector(".calculations-table", timeout=5000)
        
        # Dismiss the confirmation dialog
        authenticated_page.on("dialog", lambda dialog: dialog.dismiss())
        authenticated_page.click("button:has-text('Delete')")
        
        # Calculation should still be in table
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("88 × 22")
    
    def test_delete_multiple_calculations(self, authenticated_page: Page):
        """POSITIVE: Test deleting multiple calculations"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Add three calculations
        calculations = [
            ("10", "2", "add"),
            ("20", "4", "subtract"),
            ("5", "3", "multiply")
        ]
        
        for op1, op2, operation in calculations:
            authenticated_page.fill("#add-operand1", op1)
            authenticated_page.fill("#add-operand2", op2)
            authenticated_page.select_option("#add-operation", operation)
            authenticated_page.click("#add-btn")
            authenticated_page.wait_for_selector(".message.success", timeout=5000)
        
        # Verify all three are displayed
        expect(authenticated_page.locator(".calculations-table tbody tr")).to_have_count(3)
        
        # Delete first calculation
        authenticated_page.on("dialog", lambda dialog: dialog.accept())
        authenticated_page.locator("button:has-text('Delete')").first.click()
        authenticated_page.wait_for_selector(".message.success", timeout=5000)
        
        # Should have 2 remaining
        expect(authenticated_page.locator(".calculations-table tbody tr")).to_have_count(2)
    
    def test_delete_nonexistent_calculation(self, authenticated_page: Page):
        """NEGATIVE: Test deleting a calculation that doesn't exist"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # Try to delete nonexistent calculation directly via API
        result = authenticated_page.evaluate("""
            async () => {
                const token = localStorage.getItem('token');
                const response = await fetch('http://localhost:8000/calculations/99999', {
                    method: 'DELETE',
                    headers: { 'Authorization': `Bearer ${token}` }
                });
                return response.status;
            }
        """)
        
        assert result == 404


class TestBREADWorkflow:
    """Integration tests for complete BREAD workflow"""
    
    def test_complete_bread_workflow(self, authenticated_page: Page):
        """POSITIVE: Test complete workflow: Add -> Browse -> Read -> Edit -> Delete"""
        authenticated_page.goto("http://localhost:8000/calculations.html")
        
        # 1. ADD - Create a new calculation
        authenticated_page.fill("#add-operand1", "100")
        authenticated_page.fill("#add-operand2", "25")
        authenticated_page.select_option("#add-operation", "divide")
        authenticated_page.click("#add-btn")
        expect(authenticated_page.locator(".message.success")).to_contain_text("100 ÷ 25 = 4")
        
        # 2. BROWSE - Verify it appears in the list
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("100 ÷ 25")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("4")
        
        # 3. READ - Open for editing
        authenticated_page.click("button:has-text('Edit')")
        expect(authenticated_page.locator("#edit-modal")).to_have_class(re.compile("active"))
        expect(authenticated_page.locator("#edit-operand1")).to_have_value("100")
        
        # 4. EDIT - Update the calculation
        authenticated_page.fill("#edit-operand1", "200")
        authenticated_page.fill("#edit-operand2", "50")
        authenticated_page.select_option("#edit-operation", "multiply")
        authenticated_page.click("#edit-calculation-form button[type='submit']")
        expect(authenticated_page.locator(".message.success")).to_contain_text("200 × 50 = 10000")
        
        # Verify changes in browse list
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("200 × 50")
        expect(authenticated_page.locator(".calculations-table")).to_contain_text("10000")
        
        # 5. DELETE - Remove the calculation
        authenticated_page.on("dialog", lambda dialog: dialog.accept())
        authenticated_page.click("button:has-text('Delete')")
        expect(authenticated_page.locator(".message.success")).to_contain_text("deleted successfully")
        expect(authenticated_page.locator("#calculations-list")).to_contain_text("No calculations yet")
    
    def test_unauthorized_access_redirects_to_login(self, page: Page):
        """NEGATIVE: Test that unauthorized access redirects to login"""
        # Clear any existing authentication
        page.evaluate("localStorage.clear()")
        
        # Try to access calculations page
        page.goto("http://localhost:8000/calculations.html")
        
        # Should redirect to login
        page.wait_for_url("**/login.html", timeout=5000)
    
    def test_multiple_users_isolated_calculations(self, page: Page):
        """Test that calculations are isolated between different users"""
        import time
        
        # User 1: Register, login, add calculation
        timestamp1 = int(time.time() * 1000)
        user1 = f"user1_{timestamp1}"
        
        page.goto("http://localhost:8000/register.html")
        page.fill("#username", user1)
        page.fill("#email", f"{user1}@example.com")
        page.fill("#password", "Test123456")
        page.fill("#confirm-password", "Test123456")
        page.click("button[type='submit']")
        page.wait_for_url("**/login.html", timeout=5000)
        
        page.fill("input[name='username']", user1)
        page.fill("input[name='password']", "Test123456")
        page.click("button[type='submit']")
        page.wait_for_url("**/app", timeout=5000)
        
        page.goto("http://localhost:8000/calculations.html")
        page.fill("#add-operand1", "111")
        page.fill("#add-operand2", "222")
        page.select_option("#add-operation", "add")
        page.click("#add-btn")
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Logout user 1
        page.evaluate("localStorage.clear()")
        
        # User 2: Register, login, check calculations
        time.sleep(1)  # Ensure different timestamp
        timestamp2 = int(time.time() * 1000)
        user2 = f"user2_{timestamp2}"
        
        page.goto("http://localhost:8000/register.html")
        page.fill("#username", user2)
        page.fill("#email", f"{user2}@example.com")
        page.fill("#password", "Test123456")
        page.fill("#confirm-password", "Test123456")
        page.click("button[type='submit']")
        page.wait_for_url("**/login.html", timeout=5000)
        
        page.fill("input[name='username']", user2)
        page.fill("input[name='password']", "Test123456")
        page.click("button[type='submit']")
        page.wait_for_url("**/app", timeout=5000)
        
        page.goto("http://localhost:8000/calculations.html")
        
        # User 2 should see no calculations
        expect(page.locator("#calculations-list")).to_contain_text("No calculations yet")


class TestPowerAndModuloOperations:
    """Tests for power and modulo operations - Module 15."""
    
    def test_add_calculation_with_power_operation(self, authenticated_page: Page):
        """Test adding a calculation with power (exponentiation) operation."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Fill add form with power operation: 2^8 = 256
        page.select_option("#add-operation", "power")
        page.fill("#add-operand1", "2")
        page.fill("#add-operand2", "8")
        page.click("#add-calculation-btn")
        
        # Wait for success message
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Verify calculation appears in list with correct symbol
        expect(page.locator("#calculations-list")).to_contain_text("2 ^ 8 = 256")
    
    def test_add_calculation_with_modulo_operation(self, authenticated_page: Page):
        """Test adding a calculation with modulo operation."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Fill add form with modulo operation: 17 % 5 = 2
        page.select_option("#add-operation", "modulo")
        page.fill("#add-operand1", "17")
        page.fill("#add-operand2", "5")
        page.click("#add-calculation-btn")
        
        # Wait for success message
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Verify calculation appears in list
        expect(page.locator("#calculations-list")).to_contain_text("17 % 5 = 2")
    
    def test_power_with_negative_exponent(self, authenticated_page: Page):
        """Test power operation with negative exponent."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # 2^-3 = 0.125
        page.select_option("#add-operation", "power")
        page.fill("#add-operand1", "2")
        page.fill("#add-operand2", "-3")
        page.click("#add-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("2 ^ -3 = 0.125")
    
    def test_power_with_decimal_values(self, authenticated_page: Page):
        """Test power operation with decimal values."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # 2.5^2 = 6.25
        page.select_option("#add-operation", "power")
        page.fill("#add-operand1", "2.5")
        page.fill("#add-operand2", "2")
        page.click("#add-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("2.5 ^ 2 = 6.25")
    
    def test_modulo_by_zero_validation(self, authenticated_page: Page):
        """Test that modulo by zero shows validation error."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Try modulo by zero: 10 % 0
        page.select_option("#add-operation", "modulo")
        page.fill("#add-operand1", "10")
        page.fill("#add-operand2", "0")
        page.click("#add-calculation-btn")
        
        # Should show error message
        error_message = page.locator(".message.error")
        expect(error_message).to_be_visible(timeout=3000)
        expect(error_message).to_contain_text("Cannot calculate modulo with zero divisor")
    
    def test_modulo_with_negative_numbers(self, authenticated_page: Page):
        """Test modulo operation with negative numbers."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # -10 % 3 = 2 (Python's modulo behavior)
        page.select_option("#add-operation", "modulo")
        page.fill("#add-operand1", "-10")
        page.fill("#add-operand2", "3")
        page.click("#add-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("-10 % 3 = 2")
    
    def test_edit_calculation_to_power(self, authenticated_page: Page):
        """Test editing existing calculation to use power operation."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # First, add a simple addition
        page.select_option("#add-operation", "add")
        page.fill("#add-operand1", "5")
        page.fill("#add-operand2", "3")
        page.click("#add-calculation-btn")
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Now edit it to power operation: 5^3 = 125
        edit_btn = page.locator("button.edit-btn").first
        edit_btn.click()
        
        # Wait for edit modal
        page.wait_for_selector("#edit-modal[style*='block']", timeout=3000)
        
        # Change to power operation
        page.select_option("#edit-operation", "power")
        page.fill("#edit-operand1", "5")
        page.fill("#edit-operand2", "3")
        page.click("#update-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("5 ^ 3 = 125")
    
    def test_edit_calculation_to_modulo(self, authenticated_page: Page):
        """Test editing existing calculation to use modulo operation."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # First, add a multiplication
        page.select_option("#add-operation", "multiply")
        page.fill("#add-operand1", "6")
        page.fill("#add-operand2", "7")
        page.click("#add-calculation-btn")
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Edit to modulo: 20 % 6 = 2
        edit_btn = page.locator("button.edit-btn").first
        edit_btn.click()
        page.wait_for_selector("#edit-modal[style*='block']", timeout=3000)
        
        page.select_option("#edit-operation", "modulo")
        page.fill("#edit-operand1", "20")
        page.fill("#edit-operand2", "6")
        page.click("#update-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("20 % 6 = 2")
    
    def test_edit_modulo_by_zero_validation(self, authenticated_page: Page):
        """Test that editing to modulo by zero shows validation error."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Add a calculation first
        page.select_option("#add-operation", "add")
        page.fill("#add-operand1", "10")
        page.fill("#add-operand2", "5")
        page.click("#add-calculation-btn")
        page.wait_for_selector(".message.success", timeout=5000)
        
        # Try to edit to modulo by zero
        edit_btn = page.locator("button.edit-btn").first
        edit_btn.click()
        page.wait_for_selector("#edit-modal[style*='block']", timeout=3000)
        
        page.select_option("#edit-operation", "modulo")
        page.fill("#edit-operand1", "15")
        page.fill("#edit-operand2", "0")
        page.click("#update-calculation-btn")
        
        # Should show error message
        error_message = page.locator(".message.error")
        expect(error_message).to_be_visible(timeout=3000)
        expect(error_message).to_contain_text("Cannot calculate modulo with zero divisor")
    
    def test_real_world_power_scenario(self, authenticated_page: Page):
        """Test real-world power scenario: compound interest calculation."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Growth factor for 5% interest over 2 years: 1.05^2 = 1.1025
        page.select_option("#add-operation", "power")
        page.fill("#add-operand1", "1.05")
        page.fill("#add-operand2", "2")
        page.click("#add-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("1.05 ^ 2 = 1.1025")
    
    def test_real_world_modulo_scenario(self, authenticated_page: Page):
        """Test real-world modulo scenario: checking if number is even."""
        page = authenticated_page
        page.goto("http://localhost:8000/calculations.html")
        page.wait_for_load_state("networkidle")
        
        # Check if 42 is even: 42 % 2 = 0 (even)
        page.select_option("#add-operation", "modulo")
        page.fill("#add-operand1", "42")
        page.fill("#add-operand2", "2")
        page.click("#add-calculation-btn")
        
        page.wait_for_selector(".message.success", timeout=5000)
        expect(page.locator("#calculations-list")).to_contain_text("42 % 2 = 0")
