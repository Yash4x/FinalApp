# Module 11 Assignment - Current Status & Next Steps

## ✅ Already Implemented

### 1. Calculation Model (SQLAlchemy) ✅
**File**: `src/calculation_model.py`
- ✅ Fields: `id`, `user_id`, `operation`, `operand1`, `operand2`, `result`, `created_at`
- ✅ Foreign key to User model
- ✅ Result is stored (not computed on demand)
- ✅ Relationship with User model

**Current:**
```python
class Calculation(Base):
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    operation = Column(String, nullable=False)  # add, subtract, multiply, divide
    operand1 = Column(Float, nullable=False)
    operand2 = Column(Float, nullable=False)
    result = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    user = relationship("User", back_populates="calculations")
```

### 2. Pydantic Schemas ✅
**File**: `src/calculator_schemas.py`
- ✅ CalculationRequest (equivalent to CalculationCreate)
- ✅ CalculationResponse (returns result)
- ✅ CalculationHistory (equivalent to CalculationRead)
- ✅ Validations for operations

**Current schemas map to requirements:**
- `CalculationRequest` = `CalculationCreate` (has operation, operand1, operand2)
- `CalculationHistory` = `CalculationRead` (returns id, operation, operand1, operand2, result, created_at)

### 3. Tests ✅
**File**: `tests/test_calculator_integration.py`
- ✅ 19 tests for calculator functionality
- ✅ Tests all operation types (add, subtract, multiply, divide)
- ✅ Tests error cases (division by zero, invalid operation)
- ✅ Tests calculation history

### 4. CI/CD Pipeline ✅
**File**: `.github/workflows/ci-cd.yml`
- ✅ PostgreSQL service container
- ✅ Matrix testing (Python 3.11 & 3.12)
- ✅ Unit and integration tests
- ✅ Docker Hub deployment

---

## 🔧 What Needs to Be Added/Refactored

### 1. Factory Pattern (Optional but Encouraged)

**Need to create**: `src/calculator/factory.py`

This will:
- Create a factory class to return the correct operation
- Make the code more extensible
- Demonstrate design pattern knowledge

### 2. Enhanced Validation in Schemas

**Need to update**: `src/calculator_schemas.py`

Add:
- Enum for operation types (instead of string)
- Zero divisor validation at schema level
- More robust field validators

### 3. Unit Tests for Factory Pattern

**Need to create**: `tests/test_calculator_factory.py`

Test:
- Factory returns correct operation
- Factory handles invalid operation types
- Each operation class works correctly

### 4. Rename/Align Schemas

**Optional**: Rename to match assignment exactly:
- `CalculationCreate` instead of `CalculationRequest`
- `CalculationRead` instead of `CalculationHistory`

---

## 📋 Implementation Plan

### Step 1: Create Factory Pattern
```python
# src/calculator/factory.py
from enum import Enum
from src.calculator.operations import add, subtract, multiply, divide

class OperationType(str, Enum):
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"

class CalculationFactory:
    @staticmethod
    def create_calculation(operation: OperationType, a: float, b: float) -> float:
        operations = {
            OperationType.ADD: add,
            OperationType.SUBTRACT: subtract,
            OperationType.MULTIPLY: multiply,
            OperationType.DIVIDE: divide,
        }
        
        if operation not in operations:
            raise ValueError(f"Invalid operation: {operation}")
        
        return operations[operation](a, b)
```

### Step 2: Update Schemas with Enum
```python
# In src/calculator_schemas.py
from enum import Enum

class OperationType(str, Enum):
    ADD = "add"
    SUBTRACT = "subtract"
    MULTIPLY = "multiply"
    DIVIDE = "divide"

class CalculationCreate(BaseModel):
    operation: OperationType
    operand1: float = Field(..., description="First number")
    operand2: float = Field(..., description="Second number")
    
    @validator('operand2')
    def validate_division(cls, v, values):
        if 'operation' in values and values['operation'] == OperationType.DIVIDE:
            if v == 0:
                raise ValueError('Cannot divide by zero')
        return v
```

### Step 3: Update Main to Use Factory
```python
# In src/main.py
from src.calculator.factory import CalculationFactory

@app.post("/calculator", response_model=CalculationResponse)
async def calculate(calc_request: CalculationCreate, ...):
    result = CalculationFactory.create_calculation(
        calc_request.operation,
        calc_request.operand1,
        calc_request.operand2
    )
    # Save to database...
```

### Step 4: Create Unit Tests for Factory
```python
# tests/test_calculator_factory.py
import pytest
from src.calculator.factory import CalculationFactory, OperationType

def test_factory_add():
    result = CalculationFactory.create_calculation(OperationType.ADD, 5, 3)
    assert result == 8

def test_factory_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create_calculation("invalid", 5, 3)
```

---

## 🚀 Quick Setup for Module 11

### Option 1: Extend Current Repo
Keep everything in Module-10 and just add the factory pattern:
1. Add factory.py
2. Update schemas
3. Add unit tests
4. Update README

### Option 2: Fresh Start for Module 11
Copy current work to new repo and refactor:
1. Create new repo: Module-11
2. Copy all code from Module-10
3. Add factory pattern
4. Refactor to use CalculationCreate/CalculationRead naming
5. Update tests
6. Push to new repo

---

## 📝 What You Already Have vs What Assignment Asks

| Requirement | What You Have | Status |
|-------------|---------------|---------|
| Calculation Model | ✅ `calculation_model.py` | Complete |
| Fields: id, a, b, type | ✅ id, operand1, operand2, operation | Complete (different names) |
| Store result or compute | ✅ Stores result | Complete |
| Foreign key to user | ✅ user_id FK | Complete |
| CalculationCreate schema | ✅ CalculationRequest | Complete (rename needed) |
| CalculationRead schema | ✅ CalculationHistory | Complete (rename needed) |
| Validation (no zero divisor) | ✅ In endpoint logic | Need schema-level |
| Type validation | ✅ String check | Could use Enum |
| Factory pattern | ❌ Not implemented | Optional - To add |
| Unit tests | ✅ 49 total tests | Complete |
| Integration tests | ✅ With PostgreSQL | Complete |
| CI/CD with PostgreSQL | ✅ GitHub Actions | Complete |
| Docker Hub deployment | ✅ Configured | Complete |

---

## 🎯 Recommendation

Since you're ahead and already have endpoints (Module 12's work), you have 2 options:

**Option A: Minimal Changes**
1. Add factory pattern
2. Rename schemas to CalculationCreate/CalculationRead
3. Add Enum for operations
4. Add factory unit tests
5. Push to new repo

**Option B: Full Refactor**
1. Create separate "models only" branch
2. Remove endpoints (save for Module 12)
3. Add factory pattern
4. Focus on data layer only
5. Push to new repo

I recommend **Option A** - keep what you have and just add the factory pattern. You're ahead of the curve!

Want me to implement the factory pattern now?
