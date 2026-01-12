"""
Tests for Exception Handling Demos
"""

import pytest
from src.exception_handling.basic_exceptions import (
    divide_numbers,
    list_access_demo,
    type_conversion_demo,
    key_access_demo
)
from src.exception_handling.custom_exceptions import (
    validate_age,
    validate_email,
    AgeError,
    EmailError,
    ValidationError
)
from src.exception_handling.exception_demo import (
    raise_exception_demo,
    assert_demo
)


class TestBasicExceptions:
    """Tests for basic exception handling"""
    
    def test_divide_by_zero(self):
        """Test division by zero returns None"""
        result = divide_numbers(10, 0)
        assert result is None
    
    def test_normal_division(self):
        """Test normal division works"""
        result = divide_numbers(10, 2)
        assert result == 5.0
    
    def test_type_error(self):
        """Test type error handling"""
        result = divide_numbers("10", 2)
        assert result is None
    
    def test_list_index_error(self):
        """Test list index error handling"""
        result = list_access_demo([1, 2, 3], 5)
        assert result is None
    
    def test_valid_list_access(self):
        """Test valid list access"""
        result = list_access_demo([1, 2, 3], 1)
        assert result == 2
    
    def test_type_conversion_error(self):
        """Test type conversion error"""
        result = type_conversion_demo("abc")
        assert result is None
    
    def test_valid_type_conversion(self):
        """Test valid type conversion"""
        result = type_conversion_demo("123")
        assert result == 123
    
    def test_key_error(self):
        """Test key error handling"""
        result = key_access_demo({"name": "John"}, "age")
        assert result is None
    
    def test_valid_key_access(self):
        """Test valid key access"""
        result = key_access_demo({"name": "John"}, "name")
        assert result == "John"


class TestCustomExceptions:
    """Tests for custom exception handling"""
    
    def test_valid_age(self):
        """Test valid age validation"""
        assert validate_age(25) is True
    
    def test_negative_age(self):
        """Test negative age raises AgeError"""
        with pytest.raises(AgeError):
            validate_age(-5)
    
    def test_too_high_age(self):
        """Test unrealistic age raises AgeError"""
        with pytest.raises(AgeError):
            validate_age(200)
    
    def test_invalid_age_type(self):
        """Test non-integer age raises AgeError"""
        with pytest.raises(AgeError):
            validate_age("25")
    
    def test_valid_email(self):
        """Test valid email validation"""
        assert validate_email("user@example.com") is True
    
    def test_invalid_email_no_at(self):
        """Test email without @ raises EmailError"""
        with pytest.raises(EmailError):
            validate_email("invalid-email")
    
    def test_invalid_email_no_domain(self):
        """Test email without domain raises EmailError"""
        with pytest.raises(EmailError):
            validate_email("user@")
    
    def test_invalid_email_type(self):
        """Test non-string email raises EmailError"""
        with pytest.raises(EmailError):
            validate_email(123)


class TestAdvancedExceptions:
    """Tests for advanced exception handling"""
    
    def test_raise_exception_valid(self):
        """Test raising exception with valid condition"""
        # Should not raise
        raise_exception_demo(True)
    
    def test_raise_exception_invalid(self):
        """Test raising exception with invalid condition"""
        with pytest.raises(ValueError, match="Condition is False"):
            raise_exception_demo(False)
    
    def test_assert_valid(self):
        """Test assertion with valid value"""
        assert_demo(5)
    
    def test_assert_invalid(self):
        """Test assertion with invalid value"""
        with pytest.raises(AssertionError):
            assert_demo(-5)
