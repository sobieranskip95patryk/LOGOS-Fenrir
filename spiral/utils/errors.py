"""
Custom error definitions for SpiralMind Nexus
"""


class SpiralMindError(Exception):
    """Base exception for SpiralMind Nexus"""
    pass


class ConfigurationError(SpiralMindError):
    """Raised when configuration is invalid or missing"""
    pass


class PipelineExecutionError(SpiralMindError):
    """Raised when pipeline execution fails"""
    pass


class CalculationError(SpiralMindError):
    """Raised when GOKAI calculations fail"""
    pass


class ValidationError(SpiralMindError):
    """Raised when input validation fails"""
    pass


def handle_error(error: Exception, context: str = "") -> str:
    """
    Handle and format error messages
    
    Args:
        error: Exception to handle
        context: Additional context information
        
    Returns:
        Formatted error message
    """
    error_type = type(error).__name__
    error_msg = str(error)
    
    if context:
        return f"{error_type} in {context}: {error_msg}"
    else:
        return f"{error_type}: {error_msg}"


def validate_input(value, expected_type, name: str = "value"):
    """
    Validate input type and raise appropriate error
    
    Args:
        value: Value to validate
        expected_type: Expected type
        name: Name of the value for error message
        
    Raises:
        ValidationError: If validation fails
    """
    if not isinstance(value, expected_type):
        raise ValidationError(
            f"{name} must be of type {expected_type.__name__}, "
            f"got {type(value).__name__}"
        )