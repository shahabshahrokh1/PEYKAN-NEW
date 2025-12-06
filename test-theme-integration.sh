#!/bin/bash

# Theme Integration Test Script
# Tests the theme functionality according to requirements 5.1-5.5

echo "=========================================="
echo "Theme & Language Integration Test"
echo "Plus Istanbul - Default Language & Theme Fix"
echo "=========================================="
echo ""

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Test counters
PASS=0
FAIL=0
TOTAL=0

# Function to print test result
print_result() {
    local test_name=$1
    local result=$2
    local message=$3
    
    TOTAL=$((TOTAL + 1))
    
    if [ "$result" = "PASS" ]; then
        echo -e "${GREEN}✓ PASS${NC} - $test_name"
        PASS=$((PASS + 1))
    else
        echo -e "${RED}✗ FAIL${NC} - $test_name"
        echo -e "  ${YELLOW}Reason: $message${NC}"
        FAIL=$((FAIL + 1))
    fi
}

# Function to check if frontend is running
check_frontend() {
    echo -e "${BLUE}Checking if frontend is running...${NC}"
    if curl -s http://localhost:3000 > /dev/null; then
        echo -e "${GREEN}✓ Frontend is running on http://localhost:3000${NC}"
        return 0
    else
        echo -e "${RED}✗ Frontend is not running${NC}"
        echo -e "${YELLOW}Please start the frontend with: cd frontend && npm run dev${NC}"
        return 1
    fi
}

# Test 1: Check ThemeContext.tsx implementation
echo -e "\n${BLUE}Test 1: Verifying ThemeContext Implementation${NC}"
echo "----------------------------------------"

if [ -f "frontend/lib/contexts/ThemeContext.tsx" ]; then
    # Check for priority logic comments
    if grep -q "Priority 1: Check for saved user preference" frontend/lib/contexts/ThemeContext.tsx; then
        print_result "ThemeContext has priority logic documentation" "PASS"
    else
        print_result "ThemeContext has priority logic documentation" "FAIL" "Missing priority comments"
    fi
    
    # Check for validation of savedTheme
    if grep -q "savedTheme === 'light' || savedTheme === 'dark'" frontend/lib/contexts/ThemeContext.tsx; then
        print_result "ThemeContext validates savedTheme" "PASS"
    else
        print_result "ThemeContext validates savedTheme" "FAIL" "Missing validation"
    fi
    
    # Check for system preference check
    if grep -q "window.matchMedia('(prefers-color-scheme: dark)')" frontend/lib/contexts/ThemeContext.tsx; then
        print_result "ThemeContext checks system preference" "PASS"
    else
        print_result "ThemeContext checks system preference" "FAIL" "Missing system preference check"
    fi
    
    # Check for error handling
    if grep -q "try {" frontend/lib/contexts/ThemeContext.tsx && grep -q "catch" frontend/lib/contexts/ThemeContext.tsx; then
        print_result "ThemeContext has error handling" "PASS"
    else
        print_result "ThemeContext has error handling" "FAIL" "Missing try-catch block"
    fi
else
    print_result "ThemeContext.tsx exists" "FAIL" "File not found"
fi

# Test 2: Check i18n configuration
echo -e "\n${BLUE}Test 2: Verifying i18n Configuration${NC}"
echo "----------------------------------------"

if [ -f "frontend/i18n/config.js" ]; then
    if grep -q "defaultLocale.*=.*'fa'" frontend/i18n/config.js; then
        print_result "i18n defaultLocale is 'fa'" "PASS"
    else
        print_result "i18n defaultLocale is 'fa'" "FAIL" "defaultLocale is not 'fa'"
    fi
else
    print_result "i18n config.js exists" "FAIL" "File not found"
fi

# Test 3: Check middleware configuration
echo -e "\n${BLUE}Test 3: Verifying Middleware Configuration${NC}"
echo "----------------------------------------"

if [ -f "frontend/middleware.ts" ]; then
    if grep -q "localePrefix.*:.*'always'" frontend/middleware.ts; then
        print_result "Middleware has localePrefix: 'always'" "PASS"
    else
        print_result "Middleware has localePrefix: 'always'" "FAIL" "localePrefix not set to 'always'"
    fi
else
    print_result "middleware.ts exists" "FAIL" "File not found"
fi

# Test 4: Check backend Django settings
echo -e "\n${BLUE}Test 4: Verifying Backend Django Settings${NC}"
echo "----------------------------------------"

if [ -f "backend/peykan/settings.py" ]; then
    if grep -q "LANGUAGE_CODE.*=.*'fa'" backend/peykan/settings.py || grep -q "DEFAULT_LANGUAGE.*default.*=.*'fa'" backend/peykan/settings.py; then
        print_result "Django LANGUAGE_CODE defaults to 'fa'" "PASS"
    else
        print_result "Django LANGUAGE_CODE defaults to 'fa'" "FAIL" "LANGUAGE_CODE not set to 'fa'"
    fi
else
    print_result "Django settings.py exists" "FAIL" "File not found"
fi

# Test 5: Check backend middleware
echo -e "\n${BLUE}Test 5: Verifying Backend Language Middleware${NC}"
echo "----------------------------------------"

if [ -f "backend/peykan/middleware.py" ]; then
    if grep -q "request.LANGUAGE_CODE.*=.*'fa'" backend/peykan/middleware.py; then
        print_result "Language middleware defaults to 'fa'" "PASS"
    else
        print_result "Language middleware defaults to 'fa'" "FAIL" "Default language not set to 'fa'"
    fi
else
    print_result "Language middleware.py exists" "FAIL" "File not found"
fi

# Test 6: Frontend runtime tests (if frontend is running)
echo -e "\n${BLUE}Test 6: Frontend Runtime Tests${NC}"
echo "----------------------------------------"

if check_frontend; then
    echo -e "${YELLOW}Note: For complete runtime testing, please:${NC}"
    echo "1. Open http://localhost:3000 in a fresh browser"
    echo "2. Open browser DevTools (F12)"
    echo "3. Clear LocalStorage: localStorage.clear()"
    echo "4. Reload the page"
    echo "5. Check that light theme is applied by default"
    echo "6. Toggle theme and verify it saves to LocalStorage"
    echo ""
    echo -e "${YELLOW}Or open the test validation page:${NC}"
    echo "file://$(pwd)/test-theme-validation.html"
else
    echo -e "${YELLOW}Skipping runtime tests - frontend not running${NC}"
fi

# Print summary
echo ""
echo "=========================================="
echo "Test Summary"
echo "=========================================="
echo -e "Total Tests: $TOTAL"
echo -e "${GREEN}Passed: $PASS${NC}"
echo -e "${RED}Failed: $FAIL${NC}"
echo ""

if [ $FAIL -eq 0 ]; then
    echo -e "${GREEN}✓ All tests passed!${NC}"
    exit 0
else
    echo -e "${RED}✗ Some tests failed. Please review the output above.${NC}"
    exit 1
fi
