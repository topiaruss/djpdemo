#!/bin/bash

echo "=========================================="
echo "GRACEFUL DEGRADATION DEMONSTRATION"
echo "=========================================="
echo ""

# Function to run tests with specific package exclusions
run_selective_tests() {
    local exclude_packages="$1"
    local description="$2"
    
    echo "🧪 Testing: $description"
    echo "Excluding packages: ${exclude_packages:-none}"
    echo "----------------------------------------"
    
    if [ -n "$exclude_packages" ]; then
        export EXCLUDE_PACKAGES="$exclude_packages"
    else
        unset EXCLUDE_PACKAGES
    fi
    
    # Run the selective integration tests with selective settings
    uv run python -m pytest tests/test_selective_integration.py::TestSelectiveIntegration::test_graceful_degradation_summary -s --ds=tests.test_selective_settings
    
    echo ""
    echo "Running selective integration tests..."
    uv run python -m pytest tests/test_selective_integration.py -s --ds=tests.test_selective_settings --tb=short
    
    echo ""
    echo "----------------------------------------"
    echo ""
}

# Test 1: All packages available (full functionality)
run_selective_tests "" "Full functionality - all packages available"

# Test 2: Missing demo-vehicles (limited functionality)
run_selective_tests "demo-vehicles" "Missing demo-vehicles - no vehicle functionality"

# Test 3: Missing demo-properties (limited functionality)
run_selective_tests "demo-properties" "Missing demo-properties - no address functionality"

# Test 4: Missing demo-persons (severely limited functionality)
run_selective_tests "demo-persons" "Missing demo-persons - no person functionality"

# Test 5: Missing multiple packages
run_selective_tests "demo-vehicles,demo-properties" "Missing demo-vehicles and demo-properties - minimal functionality"

echo "=========================================="
echo "DEMONSTRATION COMPLETE"
echo "=========================================="
echo ""
echo "Key observations:"
echo "1. System gracefully degrades when packages are missing"
echo "2. Conditional fields only appear when their dependencies are available"
echo "3. No runtime errors occur due to missing packages"
echo "4. Tests adapt to available functionality"
echo "5. DJP hooks ensure proper app registration based on availability"
