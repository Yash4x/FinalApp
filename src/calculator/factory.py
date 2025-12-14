"""Factory pattern for calculation operations."""
from enum import Enum
from typing import Callable
from src.calculator.operations import add, subtract, multiply, divide, power, modulo


class OperationType(str, Enum):
    """Enumeration of supported calculation operations."""
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"
    POWER = "power"
    MODULO = "modulo"


class CalculationFactory:
    """Factory class for creating and executing calculations."""
    
    _operations: dict[OperationType, Callable[[float, float], float]] = {
        OperationType.ADD: add,
        OperationType.SUBTRACT: subtract,
        OperationType.MULTIPLY: multiply,
        OperationType.DIVIDE: divide,
        OperationType.POWER: power,
        OperationType.MODULO: modulo,
    }
    
    @classmethod
    def create_calculation(cls, operation: OperationType, a: float, b: float) -> float:
        """
        Create and execute a calculation based on operation type.
        
        Args:
            operation: The type of operation to perform
            a: First operand
            b: Second operand
            
        Returns:
            The result of the calculation
            
        Raises:
            ValueError: If operation type is not supported
            ZeroDivisionError: If attempting to divide by zero
        """
        if operation not in cls._operations:
            raise ValueError(f"Invalid operation type: {operation}")
        
        operation_func = cls._operations[operation]
        return operation_func(a, b)
    
    @classmethod
    def get_supported_operations(cls) -> list[str]:
        """Return list of supported operation types."""
        return [op.value for op in cls._operations.keys()]
