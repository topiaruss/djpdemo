# Django DJP Composable Components Demo

A demonstration of building composable Django applications using [Simon Willison's DJP](https://github.com/simonw/djp) (Django Plugin System).

## 🎯 Overview

This repository demonstrates how to create independent Django packages that can be composed together with graceful degradation when components are missing. It showcases a clean architecture for building modular, maintainable Django applications.

## 🚀 Quick Start

```bash
git clone <repo>
cd djpdemo
uv sync
uv run python -m pytest packages/demo-integration/tests/
```

## 📚 Documentation

- **[Implementation Guide](DETAIL.md)** - Comprehensive implementation details and architecture
- **[Fixture Composition](packages/demo-integration/FIXTURE_COMPOSITION_GUIDE.md)** - How to compose fixtures across packages
- **[Graceful Degradation](GRACEFUL_DEGRADATION_DEMONSTRATION.md)** - Testing and demonstrating graceful degradation

## ✨ Key Features

- ✅ **Independent Package Development** - Each package works standalone
- ✅ **Conditional Model Fields** - Fields added dynamically via AppConfig.ready()
- ✅ **Graceful Degradation** - System continues working when packages are missing
- ✅ **Import-Based Detection** - No central registry, just try/except imports
- ✅ **Comprehensive Testing** - Selective package exclusion testing
- ✅ **Fixture Composition** - Reusable fixtures across package boundaries

## 🏗️ Architecture

```
packages/
├── demo-persons/          # Core Person model with conditional fields
├── demo-properties/       # Address model for property management  
├── demo-vehicles/         # Vehicle model with conditional fields
└── demo-integration/      # Integration layer and comprehensive testing
```

## 🧪 Testing

Test graceful degradation by excluding packages:

```bash
# Test with demo-vehicles excluded
EXCLUDE_PACKAGES=demo-vehicles uv run python -m pytest packages/demo-integration/tests/ --ds=tests.test_selective_settings

# Run all graceful degradation scenarios
./packages/demo-integration/demonstrate_graceful_degradation.sh
```

## 🔧 Dependencies

- Python 3.11+
- Django 5.2+
- [DJP](https://github.com/simonw/djp) - Django Plugin System
- [uv](https://github.com/astral-sh/uv) - Fast Python package installer

## 📖 Learn More

See [DETAIL.md](DETAIL.md) for comprehensive implementation details, common pitfalls, and agent implementation brief.
