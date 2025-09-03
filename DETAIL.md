# DJP Composable Components - Implementation Guide

## Table of Contents
1. [Architecture Overview](#architecture-overview)
2. [Package Structure](#package-structure)
3. [Conditional Fields Implementation](#conditional-fields-implementation)
4. [Testing Strategy](#testing-strategy)
5. [Graceful Degradation](#graceful-degradation)
6. [Common Pitfalls & Lessons Learned](#common-pitfalls--lessons-learned)
7. [Agent Implementation Brief](#agent-implementation-brief)

## Architecture Overview

### Core Principles
- **Package Independence**: Each package works standalone without external dependencies
- **Conditional Integration**: Fields added only when dependencies are available
- **Graceful Degradation**: System continues working with missing components
- **Import-Based Detection**: No central registry, just try/except imports
- **DJP Integration**: Leverages Django Plugin System for modular composition

### Key Components
- **demo-persons**: Core Person model with conditional address/vehicles fields
- **demo-properties**: Address model for property management
- **demo-vehicles**: Vehicle model with conditional owner/address fields
- **demo-integration**: Integration layer and comprehensive testing

## Package Structure

### Standard Package Layout
```
packages/
├── package-name/
│   ├── package_name/
│   │   ├── __init__.py      # DJP hooks
│   │   ├── models.py        # Core models
│   │   ├── apps.py          # Custom AppConfig (if conditional fields needed)
│   │   └── admin.py         # Admin interface
│   ├── tests/
│   │   ├── conftest.py      # Package-specific fixtures
│   │   ├── test_project/    # Test Django project
│   │   └── test_*.py        # Test files
│   ├── pyproject.toml       # Package configuration
│   └── README.md            # Package documentation
```

### DJP Hooks Implementation
```python
# In __init__.py
import djp

@djp.hookimpl
def installed_apps():
    """Register this app in Django's INSTALLED_APPS"""
    return ['package_name.apps.CustomAppConfig']  # Use custom AppConfig if needed

@djp.hookimpl
def urlpatterns():
    """Register URL patterns for this app"""
    return []

@djp.hookimpl
def settings(current_settings):
    """Modify Django settings when this app is loaded"""
    pass

@djp.hookimpl
def middleware():
    """Register middleware for this app"""
    return []

@djp.hookimpl
def models():
    """Return models that can be extended by other packages"""
    from .models import YourModel
    return [YourModel]
```

## Conditional Fields Implementation

### AppConfig.ready() Pattern
```python
# In apps.py
from django.apps import AppConfig
from django.db import models

class CustomAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'package_name'
    verbose_name = 'Package Display Name'

    def ready(self):
        """Called when Django is fully loaded"""
        self._add_conditional_fields()

    def _add_conditional_fields(self):
        """Add conditional fields based on available packages"""
        from .models import YourModel

        # Check if dependency package is available and add field
        try:
            from dependency_package.models import DependencyModel
            if not hasattr(YourModel, 'conditional_field'):
                YourModel.add_to_class('conditional_field',
                    models.ForeignKey(DependencyModel, on_delete=models.CASCADE, null=True, blank=True))
        except ImportError:
            pass  # Gracefully degrade
```

### Critical Implementation Details
- **AppConfig Registration**: Must use custom AppConfig class, not just app name
- **Import Timing**: Conditional fields added after Django is fully loaded
- **Field Existence Check**: Prevent duplicate field addition with `hasattr()`
- **Error Handling**: Use try/except ImportError for graceful degradation

### Example: Person Model with Conditional Fields
```python
# In demo_persons/apps.py
def _add_conditional_fields(self):
    from .models import Person

    # Add address field if demo_properties is available
    try:
        from demo_properties.models import Address
        if not hasattr(Person, 'address'):
            Person.add_to_class('address',
                models.ForeignKey(Address, on_delete=models.CASCADE, null=True, blank=True))
    except ImportError:
        pass

    # Add vehicles field if demo_vehicles is available
    try:
        from demo_vehicles.models import Vehicle
        if not hasattr(Person, 'vehicles'):
            Person.add_to_class('vehicles',
                models.ManyToManyField(Vehicle, blank=True))
    except ImportError:
        pass
```

## Testing Strategy

### Package Independence Testing
```bash
# Test individual packages in isolation
cd packages/demo-persons
uv run python -m pytest tests/ -v

cd packages/demo-properties  
uv run python -m pytest tests/ -v

cd packages/demo-vehicles
uv run python -m pytest tests/ -v
```

### Integration Testing
```bash
# Test full integration
cd packages/demo-integration
uv run python -m pytest tests/ -v
```

### Selective Package Testing
```bash
# Test with specific packages excluded
EXCLUDE_PACKAGES=demo-vehicles,demo-properties uv run python -m pytest tests/ --ds=tests.test_selective_settings

# Test graceful degradation scenarios
./demonstrate_graceful_degradation.sh
```

### Critical Tests Added
```python
def test_conditional_fields_are_actually_present(self):
    """CRITICAL: Test that conditional fields exist when they should"""
    available_packages = detect_available_packages()
    
    if available_packages.get('demo_persons'):
        from demo_persons.models import Person
        
        # Test address field (depends on demo_properties)
        if available_packages.get('demo_properties'):
            assert hasattr(Person, 'address'), "Person.address field should exist but is missing!"
        else:
            assert not hasattr(Person, 'address'), "Person.address field should NOT exist but is present!"

def test_conditional_field_integration_works(self):
    """CRITICAL: Test that conditional fields actually function"""
    if available_packages.get('demo_persons') and available_packages.get('demo_properties'):
        from demo_persons.models import Person
        from demo_properties.models import Address
        
        address = Address.objects.create(street='123 Test St', city='Test City', state='TS', postal_code='12345')
        person = Person.objects.create(name='Test Person', email='test@test.com')
        
        # Test the conditional field actually works
        person.address = address
        person.save()
        
        person.refresh_from_db()
        assert person.address == address, "Person.address relationship not working!"

def test_app_config_registration(self):
    """CRITICAL: Test correct AppConfig classes are used"""
    from django.apps import apps
    
    if apps.is_installed('demo_persons'):
        app_config = apps.get_app_config('demo_persons')
        expected_class = 'DemoPersonsConfig'
        actual_class = app_config.__class__.__name__
        assert actual_class == expected_class, f"demo_persons should use {expected_class}, got {actual_class}"
```

## Graceful Degradation

### Package Exclusion Mechanism
- **Environment Variable Control**: `EXCLUDE_PACKAGES=demo-vehicles,demo-properties`
- **Dynamic sys.path Management**: Packages excluded from Python path
- **Selective INSTALLED_APPS**: Only available packages registered

### Selective Settings Implementation
```python
# In test_selective_settings.py
def setup_selective_packages(exclude_packages=None):
    """Setup packages with selective exclusions for testing graceful degradation"""
    if exclude_packages is None:
        exclude_packages = []
    
    repo_root = find_repo_root()
    packages_dir = repo_root / "packages"
    
    # Get the list of packages to include
    all_packages = ['demo-persons', 'demo-properties', 'demo-vehicles']
    include_packages = [pkg for pkg in all_packages if pkg not in exclude_packages]
    
    # Add only the included packages to sys.path
    for package in include_packages:
        package_path = packages_dir / package
        if package_path.exists():
            sys.path.insert(0, str(package_path))
    
    return include_packages

# Build INSTALLED_APPS based on available packages
INSTALLED_APPS = [
    'django.contrib.contenttypes',  # Required by django.contrib.auth
    'django.contrib.auth',
]

# Add available packages to INSTALLED_APPS
if 'demo-persons' in available_packages:
    INSTALLED_APPS.append('demo_persons.apps.DemoPersonsConfig')
if 'demo-properties' in available_packages:
    INSTALLED_APPS.append('demo_properties')
if 'demo-vehicles' in available_packages:
    INSTALLED_APPS.append('demo_vehicles.apps.DemoVehiclesConfig')
```

### Testing Combinations
The `demonstrate_graceful_degradation.sh` script tests:
- Full functionality (all packages)
- Missing demo-vehicles
- Missing demo-properties  
- Missing demo-persons
- Multiple package exclusions

## Common Pitfalls & Lessons Learned

### 1. AppConfig Registration Issue
**Problem**: Using just app name instead of custom AppConfig class
```python
# ❌ Wrong - conditional fields won't be added
INSTALLED_APPS = ['demo_vehicles']

# ✅ Correct - conditional fields will be added
INSTALLED_APPS = ['demo_vehicles.apps.DemoVehiclesConfig']
```

**Why It Happened**: Our tests were too superficial - they only checked if models could be imported, not if conditional fields were actually present.

**Solution**: Added comprehensive tests that validate field presence and AppConfig registration.

### 2. Testing Blind Spots
**Problem**: Tests were checking the wrong things
```python
# ❌ What we were testing (superficial)
def test_conditional_fields_adapt_to_available_packages(self):
    # Only tested if models could be imported
    # Didn't test if conditional fields were actually present

# ✅ What we should have been testing (comprehensive)
def test_conditional_fields_are_actually_present(self):
    # Tests actual field presence
    assert hasattr(Person, 'address'), "Field should exist but is missing!"
```

**Lesson**: Test the behavior, not just the implementation.

### 3. Import vs. AppConfig Timing
**Problem**: Conditional fields must be added in AppConfig.ready(), not at import time
```python
# ❌ Wrong - too early
class Person(models.Model):
    # Conditional fields added here won't work properly
    
# ✅ Correct - after Django is fully loaded
class DemoPersonsConfig(AppConfig):
    def ready(self):
        self._add_conditional_fields()  # Django is ready
```

### 4. Field Duplication Prevention
**Problem**: Fields could be added multiple times
```python
# ❌ Wrong - could add field multiple times
Person.add_to_class('address', models.ForeignKey(Address, ...))

# ✅ Correct - check if field exists first
if not hasattr(Person, 'address'):
    Person.add_to_class('address', models.ForeignKey(Address, ...))
```

## Agent Implementation Brief

### For AI Agents Implementing This System

#### 1. Package Structure Setup
```
packages/
├── your-package/
│   ├── your_package/
│   │   ├── __init__.py      # DJP hooks
│   │   ├── models.py        # Core models
│   │   ├── apps.py          # Custom AppConfig (if conditional fields needed)
│   │   └── admin.py         # Admin interface
│   ├── tests/
│   │   ├── conftest.py      # Package-specific fixtures
│   │   ├── test_project/    # Test Django project
│   │   └── test_*.py        # Test files
│   └── pyproject.toml       # Package configuration
```

#### 2. Conditional Fields Implementation
```python
# In apps.py
from django.apps import AppConfig
from django.db import models

class CustomAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'your_package'
    verbose_name = 'Your Package Display Name'

    def ready(self):
        """Called when Django is fully loaded"""
        self._add_conditional_fields()

    def _add_conditional_fields(self):
        """Add conditional fields based on available packages"""
        from .models import YourModel

        # Check if dependency package is available and add field
        try:
            from dependency_package.models import DependencyModel
            if not hasattr(YourModel, 'conditional_field'):
                YourModel.add_to_class('conditional_field',
                    models.ForeignKey(DependencyModel, on_delete=models.CASCADE, null=True, blank=True))
        except ImportError:
            pass  # Gracefully degrade
```

#### 3. DJP Hooks Implementation
```python
# In __init__.py
import djp

@djp.hookimpl
def installed_apps():
    """Register this app in Django's INSTALLED_APPS"""
    # Use custom AppConfig if you have conditional fields
    return ['your_package.apps.CustomAppConfig']

@djp.hookimpl
def urlpatterns():
    """Register URL patterns for this app"""
    return []

@djp.hookimpl
def settings(current_settings):
    """Modify Django settings when this app is loaded"""
    pass

@djp.hookimpl
def middleware():
    """Register middleware for this app"""
    return []

@djp.hookimpl
def models():
    """Return models that can be extended by other packages"""
    from .models import YourModel
    return [YourModel]
```

#### 4. Testing Configuration
```python
# In test_project/settings.py
INSTALLED_APPS = [
    'django.contrib.contenttypes',  # Required by django.contrib.auth
    'django.contrib.auth',
    'your_package.apps.CustomAppConfig',  # Custom AppConfig required for conditional fields
]
```

#### 5. Critical Testing Implementation
```python
def test_conditional_fields_are_actually_present(self):
    """CRITICAL: Test that conditional fields exist when they should"""
    available_packages = detect_available_packages()
    
    if available_packages.get('your_package'):
        from your_package.models import YourModel
        
        # Test conditional field (depends on dependency_package)
        if available_packages.get('dependency_package'):
            assert hasattr(YourModel, 'conditional_field'), "conditional_field should exist but is missing!"
        else:
            assert not hasattr(YourModel, 'conditional_field'), "conditional_field should NOT exist but is present!"

def test_app_config_registration(self):
    """CRITICAL: Test correct AppConfig usage"""
    try:
        from django.apps import apps
        
        if apps.is_installed('your_package'):
            app_config = apps.get_app_config('your_package')
            expected_class = 'CustomAppConfig'
            actual_class = app_config.__class__.__name__
            assert actual_class == expected_class, f"your_package should use {expected_class}, got {actual_class}"
    except ImportError:
        print("Django apps module not available - skipping AppConfig tests")
```

#### 6. Package Detection Function
```python
def detect_available_packages():
    """Detect which packages are currently available"""
    available_packages = {}
    
    # Check your_package
    try:
        import your_package
        available_packages['your_package'] = True
    except ImportError:
        available_packages['your_package'] = False
    
    # Check dependency_package
    try:
        import dependency_package
        available_packages['dependency_package'] = True
    except ImportError:
        available_packages['dependency_package'] = False
    
    return available_packages
```

### Implementation Checklist for Agents

1. ✅ **Create package structure** with DJP hooks
2. ✅ **Implement conditional fields** in custom AppConfig.ready()
3. ✅ **Use correct AppConfig registration** in DJP hooks
4. ✅ **Add comprehensive testing** including field presence validation
5. ✅ **Test AppConfig registration** to ensure correct classes used
6. ✅ **Implement graceful degradation** with try/except ImportError
7. ✅ **Test selective package exclusion** to verify graceful degradation
8. ✅ **Document common pitfalls** and lessons learned

### Key Success Factors

- **Custom AppConfig Required**: For packages with conditional fields
- **Test Field Presence**: Not just model imports
- **Validate AppConfig Registration**: Ensure correct classes used
- **Comprehensive Testing**: Cover all graceful degradation scenarios
- **Import-Based Detection**: No central registry needed

This system provides a robust foundation for building composable Django applications with graceful degradation and comprehensive testing.
