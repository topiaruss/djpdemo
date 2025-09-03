# Fixture Composition Guide

This guide demonstrates how to compose lower-level package fixtures at the integration level, showing the power of the DJP architecture.

## Overview

The `demo-integration` package demonstrates how to create high-level fixtures that combine functionality from multiple lower-level packages. This pattern allows you to:

1. **Reuse lower-level fixtures** from individual packages
2. **Compose complex scenarios** that require multiple packages
3. **Maintain clean separation** between package levels
4. **Leverage conditional fields** that are only available when packages are integrated

## Critical Implementation Requirements

### AppConfig Registration
**IMPORTANT**: For conditional fields to work, packages must be registered with their custom AppConfig classes:

```python
# ❌ Wrong - conditional fields won't be added
INSTALLED_APPS = ['demo_vehicles']

# ✅ Correct - conditional fields will be added
INSTALLED_APPS = ['demo_vehicles.apps.DemoVehiclesConfig']
```

### Testing Conditional Fields
Always test that conditional fields are actually present, not just that models can be imported:

```python
def test_conditional_fields_are_actually_present(self):
    """CRITICAL: Test that conditional fields exist when they should"""
    from demo_persons.models import Person
    
    # Test address field (depends on demo_properties)
    if available_packages.get('demo_properties'):
        assert hasattr(Person, 'address'), "Person.address field should exist but is missing!"
    else:
        assert not hasattr(Person, 'address'), "Person.address field should NOT exist but is present!"
```

## Available Fixtures

### Basic Composition Fixtures

#### `person_with_address()`
Creates a Person with an Address already connected using the conditional `address` field.

```python
def test_person_with_address_fixture(self, person_with_address):
    # person_with_address is a Person instance with address already set
    assert person_with_address.address.street == '123 Main St'
    assert person_with_address.address.city == 'Anytown'
```

#### `person_with_vehicle()`
Creates a Person with a Vehicle already connected using the conditional `vehicles` field.

```python
def test_person_with_vehicle_fixture(self, person_with_vehicle):
    # person_with_vehicle is a Person instance with vehicle already added
    assert person_with_vehicle.vehicles.count() == 1
    vehicle = person_with_vehicle.vehicles.first()
    assert vehicle.make == 'Toyota'
```

#### `vehicle_with_owner_and_address()`
Creates a Vehicle with both `registered_keeper` (Person) and `registered_address` (Address) connected using conditional fields.

```python
def test_vehicle_with_owner_and_address_fixture(self, vehicle_with_owner_and_address):
    # Check if conditional fields are available and connected
    if hasattr(vehicle_with_owner_and_address, 'registered_keeper'):
        assert vehicle_with_owner_and_address.registered_keeper.name == 'Bob Wilson'
    
    if hasattr(vehicle_with_owner_and_address, 'registered_address'):
        assert vehicle_with_owner_and_address.registered_address.street == '456 Oak Ave'
```

### Complex Integration Fixtures

#### `complete_integration_scenario()`
Creates a complete scenario with Person, Address, and Vehicle all interconnected.

```python
def test_complete_integration_scenario_fixture(self, complete_integration_scenario):
    # Returns a dictionary with all three objects connected
    person = complete_integration_scenario['person']
    address = complete_integration_scenario['address']
    vehicle = complete_integration_scenario['vehicle']
    
    # All relationships are already established
    assert person.address == address
    assert vehicle in person.vehicles.all()
```

## How It Works

### 1. Import Models from Different Packages
```python
from demo_persons.models import Person
from demo_properties.models import Address
from demo_vehicles.models import Vehicle
```

### 2. Create Instances Using Conditional Fields
```python
# Create the address first
address = Address.objects.create(street='123 Main St', city='Anytown', ...)

# Create the person
person = Person.objects.create(name='John Doe', email='john@example.com', ...)

# Connect them using the conditional field
person.address = address
person.save()
```

### 3. Handle Conditional Field Availability
```python
# Check if conditional fields are available before using them
if hasattr(vehicle, 'registered_keeper'):
    vehicle.registered_keeper = person
    vehicle.save()
```

### 4. Return Composed Objects
```python
return {
    'person': person,
    'address': address,
    'vehicle': vehicle
}
```

## Testing Fixture Composition

### Test Individual Fixtures
```python
def test_person_with_address_fixture(self, person_with_address):
    """Test the person_with_address fixture works correctly"""
    assert person_with_address.name == 'John Doe'
    assert person_with_address.address.street == '123 Main St'
    assert person_with_address.address.city == 'Anytown'
```

### Test Fixture Reusability
```python
def test_fixture_reusability(self, person_with_address, person_with_vehicle):
    """Test that fixtures can be used multiple times"""
    # Each fixture call creates fresh objects
    assert person_with_address.id != person_with_vehicle.id
    assert person_with_address.name != person_with_vehicle.name
```

### Test Database Isolation
```python
def test_fixture_database_isolation(self, person_with_address):
    """Test that fixtures maintain database isolation"""
    # Fixtures should clean up after themselves
    person_count = Person.objects.count()
    address_count = Address.objects.count()
    
    # After test, counts should be back to original state
    # (assuming proper test database setup)
```

## Best Practices

### 1. Always Check Conditional Field Availability
```python
# ✅ Good - check before using
if hasattr(person, 'address'):
    person.address = address
    person.save()

# ❌ Bad - assume field exists
person.address = address  # AttributeError if field not available
```

### 2. Use Descriptive Fixture Names
```python
# ✅ Good - clear what the fixture provides
person_with_address_and_vehicle()

# ❌ Bad - unclear what's included
complex_fixture()
```

### 3. Handle Missing Dependencies Gracefully
```python
def test_conditional_integration(self, available_packages):
    """Test integration with available packages only"""
    if available_packages.get('demo_persons') and available_packages.get('demo_properties'):
        # Test full integration
        person = Person.objects.create(name='Test')
        address = Address.objects.create(street='Test St')
        person.address = address
        person.save()
    else:
        # Skip test if dependencies missing
        pytest.skip("Required packages not available")
```

### 4. Test Both Presence and Functionality
```python
def test_comprehensive_conditional_fields(self):
    """Test that conditional fields exist AND work"""
    # Test presence
    assert hasattr(Person, 'address'), "Field should exist"
    
    # Test functionality
    address = Address.objects.create(street='Test')
    person = Person.objects.create(name='Test')
    person.address = address
    person.save()
    
    person.refresh_from_db()
    assert person.address == address, "Field should work"
```

## Troubleshooting

### Conditional Fields Not Appearing
1. **Check AppConfig Registration**: Ensure custom AppConfig is used in INSTALLED_APPS
2. **Verify AppConfig.ready()**: Conditional fields must be added in ready() method
3. **Check Import Errors**: Use try/except ImportError for graceful degradation
4. **Test Field Presence**: Use `hasattr()` to verify fields exist

### Fixture Composition Failures
1. **Check Package Availability**: Verify all required packages are installed
2. **Check Conditional Fields**: Ensure conditional fields are present before using
3. **Verify Database State**: Check that objects are created and saved properly
4. **Test Isolation**: Ensure fixtures don't interfere with each other

## Integration with Graceful Degradation

The fixture composition system works seamlessly with the graceful degradation testing:

```bash
# Test with specific packages excluded
EXCLUDE_PACKAGES=demo-vehicles uv run python -m pytest tests/ --ds=tests.test_selective_settings

# Fixtures automatically adapt to available packages
# - person_with_vehicle() will be skipped if demo-vehicles missing
# - person_with_address() will work if demo-properties available
# - complete_integration_scenario() adapts to available components
```

This architecture provides a robust foundation for building complex, composable Django applications with comprehensive testing and graceful degradation.
