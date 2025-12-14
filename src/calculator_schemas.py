"""Pydantic schemas for calculator operations."""
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from src.calculator.factory import OperationType


class CalculationCreate(BaseModel):
    """Schema for creating a new calculation."""
    
    operation: OperationType = Field(..., description="Operation type: add, subtract, multiply, divide")
    operand1: float = Field(..., description="First number (a)", alias="a")
    operand2: float = Field(..., description="Second number (b)", alias="b")
    
    @field_validator('operand2')
    @classmethod
    def validate_division_by_zero(cls, v, info):
        """Validate that division by zero is not attempted."""
        if info.data.get('operation') == OperationType.DIVIDE and v == 0:
            raise ValueError('Cannot divide by zero')
        return v
    
    class Config:
        populate_by_name = True
        use_enum_values = True


class CalculationRequest(BaseModel):
    """Legacy schema for calculator operation request (for backward compatibility)."""
    
    operation: str = Field(..., description="Operation: add, subtract, multiply, divide")
    operand1: float = Field(..., description="First number")
    operand2: float = Field(..., description="Second number")


class CalculationResponse(BaseModel):
    """Schema for calculator operation response."""
    
    operation: str
    operand1: float
    operand2: float
    result: float
    message: str
    
    model_config = {"from_attributes": True}


class CalculationRead(BaseModel):
    """Schema for reading calculation data."""
    
    id: int
    operation: str
    operand1: float = Field(..., alias="a")
    operand2: float = Field(..., alias="b")
    result: float
    created_at: datetime
    
    class Config:
        from_attributes = True
        populate_by_name = True


class CalculationHistory(BaseModel):
    """Legacy schema for calculation history (for backward compatibility)."""
    
    id: int
    operation: str
    operand1: float
    operand2: float
    result: float
    created_at: datetime
    
    model_config = {"from_attributes": True}


class Token(BaseModel):
    """Schema for authentication token."""
    
    access_token: str
    token_type: str


class LoginRequest(BaseModel):
    """Schema for login request."""
    
    username: str
    password: str
