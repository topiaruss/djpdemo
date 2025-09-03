#!/bin/bash

# Test runner script for demo-persons package
# This script sets the correct Django settings and runs pytest

echo "Running tests for demo-persons package..."
echo "Django settings: tests.test_project.settings"
echo "=========================================="

# Set Django settings module
export DJANGO_SETTINGS_MODULE=tests.test_project.settings

# Run pytest with verbose output
uv run python -m pytest tests/ -v

echo "=========================================="
echo "Tests completed!"


