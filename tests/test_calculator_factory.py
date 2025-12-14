"""Unit tests for calculator factory pattern."""
import pytest
from src.calculator.factory import CalculationFactory, OperationType


class TestCalculationFactory:
    """Test suite for CalculationFactory."""
    
    def test_factory_add_operation(self):
        """Test factory creates correct addition calculation."""
        result = CalculationFactory.create_calculation(OperationType.ADD, 5.0, 3.0)
        assert result == 8.0
    
    def test_factory_subtract_operation(self):
        """Test factory creates correct subtraction calculation."""
        result = CalculationFactory.create_calculation(OperationType.SUBTRACT, 10.0, 4.0)
        assert result == 6.0
    
    def test_factory_multiply_operation(self):
        """Test factory creates correct multiplication calculation."""
        result = CalculationFactory.create_calculation(OperationType.MULTIPLY, 6.0, 7.0)
        assert result == 42.0
    
    def test_factory_divide_operation(self):
        """Test factory creates correct division calculation."""
        result = CalculationFactory.create_calculation(OperationType.DIVIDE, 15.0, 3.0)
        assert result == 5.0
    
    def test_factory_divide_by_zero(self):
        """Test factory raises error on division by zero."""
        with pytest.raises(ZeroDivisionError):
            CalculationFactory.create_calculation(OperationType.DIVIDE, 10.0, 0.0)
    
    def test_factory_with_negative_numbers(self):
        """Test factory handles negative numbers correctly."""
        result = CalculationFactory.create_calculation(OperationType.ADD, -5.0, 3.0)
        assert result == -2.0
    
    def test_factory_with_decimals(self):
        """Test factory handles decimal numbers correctly."""
        result = CalculationFactory.create_calculation(OperationType.MULTIPLY, 2.5, 4.0)
        assert result == 10.0
    
    def test_factory_get_supported_operations(self):
        """Test factory returns list of supported operations."""
        operations = CalculationFactory.get_supported_operations()
        assert "add" in operations
        assert "subtract" in operations
        assert "multiply" in operations
        assert "divide" in operations
        assert "power" in operations
        assert "modulo" in operations
        assert len(operations) == 6


class TestOperationType:
    """Test suite for OperationType enum."""
    
    def test_operation_type_values(self):
        """Test OperationType enum has correct values."""
        assert OperationType.ADD.value == "add"
        assert OperationType.SUBTRACT.value == "subtract"
        assert OperationType.MULTIPLY.value == "multiply"
        assert OperationType.DIVIDE.value == "divide"
    
    def test_operation_type_from_string(self):
        """Test OperationType can be created from string."""
        op = OperationType("add")
        assert op == OperationType.ADD
    
    def test_operation_type_invalid_string(self):
        """Test OperationType raises error for invalid string."""
        with pytest.raises(ValueError):
            OperationType("invalid")


class TestCalculationCreateValidation:
    """Test suite for CalculationCreate schema validation."""
    
    def test_calculation_create_valid_data(self):
        """Test CalculationCreate accepts valid data."""
        from src.calculator_schemas import CalculationCreate
        
        calc = CalculationCreate(
            operation=OperationType.ADD,
            operand1=5.0,
            operand2=3.0
        )
        assert calc.operation == OperationType.ADD
        assert calc.operand1 == 5.0
        assert calc.operand2 == 3.0
    
    def test_calculation_create_with_aliases(self):
        """Test CalculationCreate accepts data with aliases (a, b)."""
        from src.calculator_schemas import CalculationCreate
        
        calc = CalculationCreate(
            operation="add",
            a=5.0,
            b=3.0
        )
        assert calc.operand1 == 5.0
        assert calc.operand2 == 3.0
    
    def test_calculation_create_division_by_zero_validation(self):
        """Test CalculationCreate validates division by zero."""
        from src.calculator_schemas import CalculationCreate
        from pydantic import ValidationError
        
        with pytest.raises(ValidationError) as exc_info:
            CalculationCreate(
                operation=OperationType.DIVIDE,
                operand1=10.0,
                operand2=0.0
            )
        assert "Cannot divide by zero" in str(exc_info.value)
    
    def test_calculation_create_invalid_operation(self):
        """Test CalculationCreate rejects invalid operation."""
        from src.calculator_schemas import CalculationCreate
        from pydantic import ValidationError
        
        with pytest.raises(ValidationError):
            CalculationCreate(
                operation="invalid",
                operand1=5.0,
                operand2=3.0
            )
    
    def test_calculation_create_non_zero_division_allowed(self):
        """Test CalculationCreate allows division by non-zero."""
        from src.calculator_schemas import CalculationCreate
        
        calc = CalculationCreate(
            operation=OperationType.DIVIDE,
            operand1=10.0,
            operand2=2.0
        )
        assert calc.operand2 == 2.0
