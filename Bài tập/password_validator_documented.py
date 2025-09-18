"""
Password validation module with comprehensive documentation.
This module provides functions to validate password strength according to common security standards.
"""

from typing import Union


def is_strong_password(password: str) -> bool:
    """
    Validates whether a password meets strong password criteria.
    
    A password is considered strong if it meets ALL of the following requirements:
    - At least 8 characters long
    - Contains at least one uppercase letter (A-Z)
    - Contains at least one lowercase letter (a-z)  
    - Contains at least one digit (0-9)
    
    Args:
        password (str): The password string to validate. Can contain any characters
                       including spaces, special characters, and unicode.
    
    Returns:
        bool: True if the password meets all strength criteria, False otherwise.
              Returns False for empty strings or None values.
    
    Raises:
        TypeError: If password is not a string type.
    
    Examples:
        >>> is_strong_password("MySecure123")
        True
        
        >>> is_strong_password("weakpass")
        False
        
        >>> is_strong_password("ALLUPPERCASE123")
        False
        
        >>> is_strong_password("lowercase123")
        False
        
        >>> is_strong_password("NoNumbers!")
        False
        
        >>> is_strong_password("Short1A")
        False
        
        >>> is_strong_password("Complex@Password2024")
        True
        
        >>> is_strong_password("")
        False
    
    Note:
        This function only checks basic strength criteria. For production use,
        consider additional checks like:
        - Special character requirements
        - Dictionary word detection
        - Common password pattern detection
        - Maximum length limits
    """
    # Type validation
    if not isinstance(password, str):
        raise TypeError(f"Password must be a string, got {type(password).__name__}")
    
    # Length check - minimum 8 characters
    if len(password) < 8:
        return False
    
    # Initialize flags for required character types
    has_upper = False
    has_lower = False
    has_digit = False
    
    # Check each character for required types
    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        
        # Early termination optimization - if all requirements met
        if has_upper and has_lower and has_digit:
            break
    
    # Return True only if ALL requirements are met
    return has_upper and has_lower and has_digit


def get_password_strength_details(password: str) -> dict:
    """
    Provides detailed analysis of password strength with specific feedback.
    
    Args:
        password (str): The password to analyze.
    
    Returns:
        dict: A dictionary containing:
            - 'is_strong' (bool): Whether password meets all criteria
            - 'length_ok' (bool): Whether length requirement is met
            - 'has_upper' (bool): Whether contains uppercase letters
            - 'has_lower' (bool): Whether contains lowercase letters
            - 'has_digit' (bool): Whether contains digits
            - 'score' (int): Strength score from 0-4
            - 'missing_requirements' (list): List of missing requirements
            - 'suggestions' (list): List of improvement suggestions
    
    Examples:
        >>> details = get_password_strength_details("weak")
        >>> print(details['missing_requirements'])
        ['minimum 8 characters', 'uppercase letters', 'digits']
    """
    if not isinstance(password, str):
        raise TypeError(f"Password must be a string, got {type(password).__name__}")
    
    # Check individual requirements
    length_ok = len(password) >= 8
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    
    # Calculate score
    score = sum([length_ok, has_upper, has_lower, has_digit])
    is_strong = score == 4
    
    # Identify missing requirements
    missing = []
    suggestions = []
    
    if not length_ok:
        missing.append("minimum 8 characters")
        suggestions.append(f"Add {8 - len(password)} more characters")
    
    if not has_upper:
        missing.append("uppercase letters")
        suggestions.append("Add at least one uppercase letter (A-Z)")
    
    if not has_lower:
        missing.append("lowercase letters") 
        suggestions.append("Add at least one lowercase letter (a-z)")
    
    if not has_digit:
        missing.append("digits")
        suggestions.append("Add at least one number (0-9)")
    
    return {
        'is_strong': is_strong,
        'length_ok': length_ok,
        'has_upper': has_upper,
        'has_lower': has_lower,
        'has_digit': has_digit,
        'score': score,
        'missing_requirements': missing,
        'suggestions': suggestions,
        'length': len(password)
    }


# Example usage and demonstration
if __name__ == "__main__":
    # Test cases for documentation
    test_passwords = [
        "MySecure123",      # Strong password
        "weakpass",         # Too weak
        "ALLUPPERCASE123",  # No lowercase
        "lowercase123",     # No uppercase
        "NoNumbers!",       # No digits
        "Short1A",          # Too short
        "",                 # Empty
        "Complex@Password2024"  # Very strong
    ]
    
    print("=== PASSWORD STRENGTH VALIDATION DEMO ===\n")
    
    for password in test_passwords:
        result = is_strong_password(password)
        details = get_password_strength_details(password)
        
        print(f"Password: '{password}'")
        print(f"Strong: {result}")
        print(f"Score: {details['score']}/4")
        if not result:
            print(f"Missing: {', '.join(details['missing_requirements'])}")
            print(f"Suggestions: {'; '.join(details['suggestions'])}")
        print("-" * 50)