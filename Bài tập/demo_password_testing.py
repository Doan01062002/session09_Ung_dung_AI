"""
Demo script to showcase password validation testing and documentation.
This script demonstrates how AI can help create comprehensive tests and documentation.
"""

import sys
import os

# Ensure we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def demo_password_validation():
    """Demonstrate password validation with various examples."""
    from password_validator_documented import is_strong_password, get_password_strength_details
    
    print("=" * 80)
    print("PASSWORD VALIDATION DEMONSTRATION")
    print("=" * 80)
    
    # Test cases to demonstrate different scenarios
    test_cases = [
        ("MySecure123", "Strong password example"),
        ("weakpass", "Weak password - missing uppercase and digits"),
        ("PASSWORD123", "Missing lowercase letters"),
        ("password123", "Missing uppercase letters"),
        ("PasswordABC", "Missing digits"),
        ("Pass1", "Too short (only 5 characters)"),
        ("", "Empty password"),
        ("VeryLongPasswordWith123", "Long strong password"),
        ("🔒Secure1", "Password with emoji"),
        ("Pássw0rd", "Password with accented characters")
    ]
    
    for password, description in test_cases:
        print(f"\nTest Case: {description}")
        print(f"Password: '{password}'")
        print("-" * 40)
        
        try:
            # Basic validation
            is_strong = is_strong_password(password)
            print(f"Is Strong: {is_strong}")
            
            # Detailed analysis
            details = get_password_strength_details(password)
            print(f"Length: {details['length']} chars (min 8: {details['length_ok']})")
            print(f"Has uppercase: {details['has_upper']}")
            print(f"Has lowercase: {details['has_lower']}")
            print(f"Has digits: {details['has_digit']}")
            print(f"Strength score: {details['score']}/4")
            
            if details['missing_requirements']:
                print(f"Missing: {', '.join(details['missing_requirements'])}")
            
            if details['suggestions']:
                print("Suggestions:")
                for suggestion in details['suggestions']:
                    print(f"  • {suggestion}")
                    
        except Exception as e:
            print(f"Error: {e}")


def run_unit_tests():
    """Run the unit tests and show results."""
    print("\n" + "=" * 80)
    print("RUNNING UNIT TESTS")
    print("=" * 80)
    
    try:
        from test_password_validator import run_tests
        success = run_tests()
        return success
    except ImportError as e:
        print(f"Error importing test module: {e}")
        return False
    except Exception as e:
        print(f"Error running tests: {e}")
        return False


def show_documentation_example():
    """Show how the docstring documentation works."""
    from password_validator_documented import is_strong_password
    
    print("\n" + "=" * 80)
    print("DOCUMENTATION EXAMPLE")
    print("=" * 80)
    
    # Show the docstring
    print("Function docstring:")
    print(is_strong_password.__doc__)
    
    # Show help
    print("\nPython help() output:")
    help(is_strong_password)


def main():
    """Main function to run all demonstrations."""
    print("AI-POWERED SOFTWARE DEVELOPMENT DEMO")
    print("Demonstrating: Code Generation, Documentation, and Testing")
    print("\nThis demo shows how AI can help with:")
    print("• Creating comprehensive function documentation")
    print("• Generating extensive test suites")
    print("• Type hints and error handling")
    print("• Code quality improvements")
    
    # Demo 1: Password validation functionality
    demo_password_validation()
    
    # Demo 2: Unit tests
    test_success = run_unit_tests()
    
    # Demo 3: Documentation
    print("\n" + "=" * 80)
    print("DOCUMENTATION FEATURES")
    print("=" * 80)
    print("✅ Google Style docstrings")
    print("✅ Type hints for all functions")
    print("✅ Comprehensive examples")
    print("✅ Error handling documentation")
    print("✅ Usage guidelines and notes")
    
    # Summary
    print("\n" + "=" * 80)
    print("SUMMARY")
    print("=" * 80)
    
    if test_success:
        print("✅ All tests passed - Code quality verified")
    else:
        print("❌ Some tests failed - Review needed")
        
    print("✅ Comprehensive documentation created")
    print("✅ Type safety implemented")
    print("✅ Error handling added")
    print("✅ Edge cases covered")
    
    print("\nThis demonstrates how AI can significantly accelerate:")
    print("• Code documentation creation")
    print("• Test case generation")
    print("• Code quality improvements")
    print("• Best practices implementation")


if __name__ == "__main__":
    main()