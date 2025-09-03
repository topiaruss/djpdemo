#!/bin/bash

# Test runner script for demo-integration package
# This script runs integration tests to verify all packages work together

echo "Running integration tests for demo packages..."
echo "Django settings: tests.test_project.settings"
echo "=========================================="

# Set Django settings module
export DJANGO_SETTINGS_MODULE=tests.test_project.settings

# Run pytest with verbose output
uv run python -m pytest tests/ -v

echo "=========================================="
echo "Integration tests completed!"
