"""
Comprehensive test suite for password validation functions.
Run with: python -m unittest test_password_validator.py -v
"""

import unittest
import sys
import os

# Add current directory to path to import the module
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from password_validator_documented import is_strong_password, get_password_strength_details


class TestPasswordValidator(unittest.TestCase):
    """Test suite for password validation functions."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        # Valid strong passwords for testing
        self.valid_passwords = [
            "MySecure123",
            "Password1",
            "Complex@Password2024",
            "Aa1bcdef",  # Minimum valid case
            "UPPER123lower",
            "Testing123Password",
            "123AbcDefGhi",
            "PassW0rd!@#$%^&*()"
        ]
        
        # Invalid passwords categorized by failure type
        self.short_passwords = [
            "Pass1A",    # 6 chars
            "Ab1",       # 3 chars
            "1234567",   # 7 chars
            "Aa1bcd",    # 6 chars
            ""           # 0 chars
        ]
        
        self.no_uppercase = [
            "password123",
            "lowercase123",
            "abc123defg",
            "password1234567890",
            "!@#$%^&*()123abc"
        ]
        
        self.no_lowercase = [
            "PASSWORD123",
            "UPPERCASE123",
            "ABC123DEFG",
            "PASSWORD1234567890",
            "!@#$%^&*()123ABC"
        ]
        
        self.no_digits = [
            "PasswordABC",
            "UpperLower",
            "NoNumbersHere",
            "ABCDEFGHijk",
            "Password!@#$%^&*()"
        ]
        
        self.edge_cases = [
            "        ",     # Only spaces
            "Aa1     ",     # Valid chars + spaces
            "Aa1\n\t\r",    # Valid chars + whitespace
            "🔒SecurePass1", # Unicode characters
            "Pássw0rd1",    # Accented characters
        ]
    
    def test_valid_strong_passwords(self):
        """Test that valid strong passwords return True."""
        for password in self.valid_passwords:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertTrue(
                    result, 
                    f"Password '{password}' should be considered strong"
                )
    
    def test_passwords_too_short(self):
        """Test that passwords shorter than 8 characters return False."""
        for password in self.short_passwords:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertFalse(
                    result,
                    f"Password '{password}' (length {len(password)}) should be rejected for being too short"
                )
    
    def test_passwords_missing_uppercase(self):
        """Test that passwords without uppercase letters return False."""
        for password in self.no_uppercase:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertFalse(
                    result,
                    f"Password '{password}' should be rejected for missing uppercase letters"
                )
    
    def test_passwords_missing_lowercase(self):
        """Test that passwords without lowercase letters return False."""
        for password in self.no_lowercase:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertFalse(
                    result,
                    f"Password '{password}' should be rejected for missing lowercase letters"
                )
    
    def test_passwords_missing_digits(self):
        """Test that passwords without digits return False."""
        for password in self.no_digits:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertFalse(
                    result,
                    f"Password '{password}' should be rejected for missing digits"
                )
    
    def test_edge_cases(self):
        """Test edge cases and special characters."""
        # Empty string
        self.assertFalse(is_strong_password(""))
        
        # Only spaces (should fail length after strip if implemented)
        self.assertFalse(is_strong_password("        "))
        
        # Unicode and special characters
        self.assertTrue(is_strong_password("🔒SecurePass1"))  # Should pass if long enough
        self.assertTrue(is_strong_password("Pássw0rd1"))    # Should pass
        
        # Whitespace characters
        self.assertTrue(is_strong_password("Aa1     "))    # Should pass (has required chars)
        self.assertTrue(is_strong_password("Aa1\n\t\r"))   # Should pass
    
    def test_type_validation(self):
        """Test that non-string inputs raise TypeError."""
        invalid_inputs = [
            None,
            123,
            ["password"],
            {"password": "123"},
            True,
            12.34
        ]
        
        for invalid_input in invalid_inputs:
            with self.subTest(input_value=invalid_input):
                with self.assertRaises(TypeError):
                    is_strong_password(invalid_input)
    
    def test_boundary_conditions(self):
        """Test boundary conditions for password length."""
        # Exactly 7 characters (should fail)
        self.assertFalse(is_strong_password("Passw1A"))  # 7 chars
        
        # Exactly 8 characters (should pass if has all requirements)
        self.assertTrue(is_strong_password("Passwo1A"))   # 8 chars, all requirements
        
        # Very long password (should still work)
        long_password = "A1a" + "b" * 100  # 103 characters
        self.assertTrue(is_strong_password(long_password))
    
    def test_multiple_missing_requirements(self):
        """Test passwords that fail multiple requirements."""
        test_cases = [
            ("short", ["length", "uppercase", "digits"]),      # Multiple failures
            ("SHORTUPPERCASE", ["lowercase"]),                  # One failure
            ("nouppercase123", ["uppercase"]),                  # One failure
            ("NoDigitsHere", ["digits"]),                      # One failure
        ]
        
        for password, expected_missing in test_cases:
            with self.subTest(password=password):
                result = is_strong_password(password)
                self.assertFalse(result, f"Password '{password}' should be rejected")


class TestPasswordStrengthDetails(unittest.TestCase):
    """Test suite for get_password_strength_details function."""
    
    def test_strong_password_details(self):
        """Test detailed analysis for a strong password."""
        details = get_password_strength_details("MySecure123")
        
        self.assertTrue(details['is_strong'])
        self.assertTrue(details['length_ok'])
        self.assertTrue(details['has_upper'])
        self.assertTrue(details['has_lower'])
        self.assertTrue(details['has_digit'])
        self.assertEqual(details['score'], 4)
        self.assertEqual(len(details['missing_requirements']), 0)
        self.assertEqual(len(details['suggestions']), 0)
    
    def test_weak_password_details(self):
        """Test detailed analysis for a weak password."""
        details = get_password_strength_details("weak")
        
        self.assertFalse(details['is_strong'])
        self.assertFalse(details['length_ok'])
        self.assertFalse(details['has_upper'])
        self.assertTrue(details['has_lower'])
        self.assertFalse(details['has_digit'])
        self.assertEqual(details['score'], 1)  # Only lowercase
        self.assertIn("minimum 8 characters", details['missing_requirements'])
        self.assertIn("uppercase letters", details['missing_requirements'])
        self.assertIn("digits", details['missing_requirements'])
    
    def test_partial_strength_details(self):
        """Test detailed analysis for partially strong passwords."""
        # Missing only digits
        details = get_password_strength_details("PasswordABC")
        self.assertEqual(details['score'], 3)
        self.assertIn("digits", details['missing_requirements'])
        
        # Missing only uppercase
        details = get_password_strength_details("password123")
        self.assertEqual(details['score'], 3)
        self.assertIn("uppercase letters", details['missing_requirements'])


class TestIntegration(unittest.TestCase):
    """Integration tests for the password validation module."""
    
    def test_consistency_between_functions(self):
        """Test that is_strong_password and get_password_strength_details are consistent."""
        test_passwords = [
            "MySecure123",
            "weakpass",
            "UPPERCASE123",
            "lowercase123",
            "NoDigits",
            "Sh0rt",
            ""
        ]
        
        for password in test_passwords:
            with self.subTest(password=password):
                basic_result = is_strong_password(password) if password else False
                detailed_result = get_password_strength_details(password) if password else {'is_strong': False}
                
                if password:  # Only test non-empty strings
                    self.assertEqual(
                        basic_result, 
                        detailed_result['is_strong'],
                        f"Inconsistent results for password '{password}'"
                    )


# Custom test runner with detailed output
def run_tests():
    """Run all tests with detailed output."""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test classes
    suite.addTests(loader.loadTestsFromTestCase(TestPasswordValidator))
    suite.addTests(loader.loadTestsFromTestCase(TestPasswordStrengthDetails))
    suite.addTests(loader.loadTestsFromTestCase(TestIntegration))
    
    # Run tests with verbose output
    runner = unittest.TextTestRunner(verbosity=2, buffer=True)
    result = runner.run(suite)
    
    # Print summary
    print(f"\n{'='*60}")
    print(f"TESTS RUN: {result.testsRun}")
    print(f"FAILURES: {len(result.failures)}")
    print(f"ERRORS: {len(result.errors)}")
    print(f"SUCCESS RATE: {((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun * 100):.1f}%")
    print(f"{'='*60}")
    
    return result.wasSuccessful()


if __name__ == "__main__":
    # Run tests when script is executed directly
    success = run_tests()
    
    if not success:
        print("\nSome tests failed. Please check the output above.")
        sys.exit(1)
    else:
        print("\nAll tests passed successfully! ✅")