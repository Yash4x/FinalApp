"""Tests for power and modulo operations - Module 15."""
import pytest
from src.calculator.operations import power, modulo
from src.calculator.factory import CalculationFactory, OperationType


class TestPowerOperation:
    """Tests for power (exponentiation) operation."""
    
    def test_power_positive_integers(self):
        """Test power with positive integers."""
        assert power(2, 3) == 8
        assert power(5, 2) == 25
        assert power(10, 3) == 1000
    
    def test_power_with_zero_exponent(self):
        """Test any number to the power of 0 equals 1."""
        assert power(5, 0) == 1
        assert power(100, 0) == 1
        assert power(-7, 0) == 1
    
    def test_power_with_negative_exponent(self):
        """Test power with negative exponents (fractions)."""
        assert power(2, -1) == 0.5
        assert power(4, -2) == 0.0625
        assert power(10, -1) == 0.1
    
    def test_power_with_decimal_base(self):
        """Test power with decimal base."""
        assert abs(power(2.5, 2) - 6.25) < 0.0001
        assert abs(power(1.5, 3) - 3.375) < 0.0001
    
    def test_power_with_decimal_exponent(self):
        """Test power with decimal exponent (roots)."""
        assert abs(power(4, 0.5) - 2) < 0.0001  # Square root
        assert abs(power(8, 1/3) - 2) < 0.0001  # Cube root
    
    def test_power_negative_base_even_exponent(self):
        """Test negative base with even exponent gives positive result."""
        assert power(-2, 2) == 4
        assert power(-3, 4) == 81
    
    def test_power_negative_base_odd_exponent(self):
        """Test negative base with odd exponent gives negative result."""
        assert power(-2, 3) == -8
        assert power(-5, 3) == -125


class TestModuloOperation:
    """Tests for modulo operation."""
    
    def test_modulo_positive_integers(self):
        """Test modulo with positive integers."""
        assert modulo(10, 3) == 1
        assert modulo(17, 5) == 2
        assert modulo(20, 4) == 0
    
    def test_modulo_when_dividend_smaller(self):
        """Test modulo when dividend is smaller than divisor."""
        assert modulo(3, 5) == 3
        assert modulo(7, 10) == 7
    
    def test_modulo_with_negative_dividend(self):
        """Test modulo with negative dividend."""
        # Python's modulo follows mathematical definition
        assert modulo(-10, 3) == 2  # -10 = -4*3 + 2
        assert modulo(-17, 5) == 3
    
    def test_modulo_with_negative_divisor(self):
        """Test modulo with negative divisor."""
        assert modulo(10, -3) == -2
        assert modulo(17, -5) == -3
    
    def test_modulo_with_decimal_numbers(self):
        """Test modulo with decimal numbers."""
        assert abs(modulo(10.5, 3.0) - 1.5) < 0.0001
        assert abs(modulo(7.5, 2.5) - 0.0) < 0.0001
    
    def test_modulo_by_zero_raises_error(self):
        """Test that modulo by zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError) as exc_info:
            modulo(10, 0)
        assert "Cannot calculate modulo with zero divisor" in str(exc_info.value)
    
    def test_modulo_zero_dividend(self):
        """Test modulo with zero as dividend."""
        assert modulo(0, 5) == 0
        assert modulo(0, 10) == 0


class TestFactoryWithNewOperations:
    """Tests for CalculationFactory with power and modulo."""
    
    def test_factory_power_operation(self):
        """Test factory creates power calculation correctly."""
        result = CalculationFactory.create_calculation(OperationType.POWER, 3, 4)
        assert result == 81
    
    def test_factory_modulo_operation(self):
        """Test factory creates modulo calculation correctly."""
        result = CalculationFactory.create_calculation(OperationType.MODULO, 17, 5)
        assert result == 2
    
    def test_factory_modulo_by_zero_raises_error(self):
        """Test factory raises error for modulo by zero."""
        with pytest.raises(ZeroDivisionError):
            CalculationFactory.create_calculation(OperationType.MODULO, 10, 0)
    
    def test_factory_supports_all_six_operations(self):
        """Test factory now supports all 6 operations."""
        operations = CalculationFactory.get_supported_operations()
        assert len(operations) == 6
        assert "add" in operations
        assert "subtract" in operations
        assert "multiply" in operations
        assert "divide" in operations
        assert "power" in operations
        assert "modulo" in operations
    
    def test_operation_type_enum_has_six_values(self):
        """Test OperationType enum has all 6 operation types."""
        assert len(OperationType) == 6
        assert OperationType.ADD.value == "add"
        assert OperationType.SUBTRACT.value == "subtract"
        assert OperationType.MULTIPLY.value == "multiply"
        assert OperationType.DIVIDE.value == "divide"
        assert OperationType.POWER.value == "power"
        assert OperationType.MODULO.value == "modulo"


class TestIntegrationPowerModulo:
    """Integration tests for power and modulo in complete workflows."""
    
    def test_power_calculation_workflow(self):
        """Test complete workflow for power calculation."""
        # 2^10 = 1024
        result = CalculationFactory.create_calculation(OperationType.POWER, 2, 10)
        assert result == 1024
    
    def test_modulo_calculation_workflow(self):
        """Test complete workflow for modulo calculation."""
        # 100 % 7 = 2
        result = CalculationFactory.create_calculation(OperationType.MODULO, 100, 7)
        assert result == 2
    
    def test_combined_operations(self):
        """Test using power and modulo in combination."""
        # (2^5) % 10 = 32 % 10 = 2
        power_result = CalculationFactory.create_calculation(OperationType.POWER, 2, 5)
        modulo_result = CalculationFactory.create_calculation(OperationType.MODULO, power_result, 10)
        assert modulo_result == 2
    
    def test_real_world_power_scenarios(self):
        """Test real-world power scenarios."""
        # Compound interest: principal * (1 + rate)^time
        # $1000 at 5% for 2 years growth factor
        growth_factor = CalculationFactory.create_calculation(OperationType.POWER, 1.05, 2)
        assert abs(growth_factor - 1.1025) < 0.0001
    
    def test_real_world_modulo_scenarios(self):
        """Test real-world modulo scenarios."""
        # Check if a number is even (n % 2 == 0)
        assert CalculationFactory.create_calculation(OperationType.MODULO, 10, 2) == 0
        assert CalculationFactory.create_calculation(OperationType.MODULO, 11, 2) == 1
        
        # Hours on a 12-hour clock
        assert CalculationFactory.create_calculation(OperationType.MODULO, 15, 12) == 3  # 3 PM
