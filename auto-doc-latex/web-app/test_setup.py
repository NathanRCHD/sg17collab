"""
Test script to verify web-app setup
Run this from the web-app directory: python test_setup.py
"""

import sys
import os

print("=" * 60)
print("TESTING WEB-APP SETUP")
print("=" * 60)

# Test 1: Python version
print("\n[TEST 1] Python version")
print(f"  Python {sys.version}")
print("  OK" if sys.version_info >= (3, 8) else "  ERROR: Python 3.8+ required")

# Test 2: Current directory
print("\n[TEST 2] Current directory")
print(f"  {os.getcwd()}")

# Test 3: Package imports
print("\n[TEST 3] Import utils package")
try:
    import utils
    print("  OK: utils package imported")
except ImportError as e:
    print(f"  ERROR: {e}")
    sys.exit(1)

# Test 4: Function imports
print("\n[TEST 4] Import functions from utils")
try:
    from utils import (
        create_zip, create_temp_directory, cleanup_old_files, copy_template,
        generate_wp_report, generate_question_report,
        validate_wp_config, validate_question_config, validate_dates, sanitize_string
    )
    print("  OK: create_zip")
    print("  OK: create_temp_directory")
    print("  OK: cleanup_old_files")
    print("  OK: copy_template")
    print("  OK: generate_wp_report")
    print("  OK: generate_question_report")
    print("  OK: validate_wp_config")
    print("  OK: validate_question_config")
    print("  OK: validate_dates")
    print("  OK: sanitize_string")
except ImportError as e:
    print(f"  ERROR: {e}")
    sys.exit(1)

# Test 5: Config module
print("\n[TEST 5] Import config")
try:
    import config
    print("  OK: config imported")
    print(f"  BASE_DIR: {config.BASE_DIR}")
    print(f"  SCRIPTS_DIR: {config.SCRIPTS_DIR}")
    print(f"  WP_TEMPLATE_DIR: {config.WP_TEMPLATE_DIR}")
    print(f"  TEMP_DIR: {config.TEMP_DIR}")
except ImportError as e:
    print(f"  ERROR: {e}")
    sys.exit(1)

# Test 6: Verify paths exist
print("\n[TEST 6] Verify paths exist")
paths_to_check = [
    ("Scripts directory", config.SCRIPTS_DIR),
    ("WP template", config.WP_TEMPLATE_DIR),
    ("Question template", config.QUESTION_TEMPLATE_DIR),
    ("Temp directory", config.TEMP_DIR),
]

for name, path in paths_to_check:
    if os.path.exists(path):
        print(f"  OK: {name} exists")
    else:
        print(f"  ERROR: {name} NOT FOUND at {path}")

# Test 7: Test create_temp_directory
print("\n[TEST 7] Test create_temp_directory()")
try:
    temp_path = create_temp_directory()
    if os.path.exists(temp_path):
        print(f"  OK: Created {temp_path}")
        # Cleanup
        import shutil
        shutil.rmtree(temp_path)
        print(f"  OK: Cleaned up test directory")
    else:
        print(f"  ERROR: Directory not created")
except Exception as e:
    print(f"  ERROR: {e}")

# Test 8: Dependencies
print("\n[TEST 8] Check dependencies")
dependencies = [
    ('flask', 'Flask'),
    ('bs4', 'BeautifulSoup'),
    ('dateutil', 'python-dateutil'),
]

for module_name, package_name in dependencies:
    try:
        __import__(module_name)
        print(f"  OK: {package_name} installed")
    except ImportError:
        print(f"  MISSING: {package_name} (install with: pip install {package_name})")

# Test 9: pycurl (optional, can be problematic)
print("\n[TEST 9] Check pycurl (used by existing scripts)")
try:
    import pycurl
    print(f"  OK: pycurl installed")
except ImportError:
    print(f"  WARNING: pycurl not installed (required by scripts-new/)")
    print(f"           Install with: pip install pycurl")

# Test 10: Validators
print("\n[TEST 10] Test validators")
try:
    # Test valid config
    valid_config = {
        'group': 17,
        'workingParty': 1,
        'place': 'Geneva',
        'start': '2025/12/03',
        'end': '2025/12/11'
    }
    errors = validate_wp_config(valid_config)
    if not errors:
        print("  OK: Valid WP config passes validation")
    else:
        print(f"  ERROR: Valid config rejected: {errors}")

    # Test invalid dates
    valid, error = validate_dates('2025/12/11', '2025/12/03')
    if not valid:
        print("  OK: Invalid dates detected (start > end)")
    else:
        print("  ERROR: Invalid dates not detected")

    # Test sanitize_string
    sanitized = sanitize_string("  Geneva <script>alert('xss')</script>  ")
    if sanitized == "Geneva scriptalert('xss')/script":
        print("  OK: String sanitization works")
    else:
        print(f"  WARNING: Sanitization result unexpected: {sanitized}")

except Exception as e:
    print(f"  ERROR: {e}")

print("\n" + "=" * 60)
print("TESTS COMPLETED")
print("=" * 60)
