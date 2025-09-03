import pytest


@pytest.fixture
def person_with_address(db):
    """Create a Person with an Address - demonstrates composing lower-level fixtures"""
    from demo_persons.models import Person
    from demo_properties.models import Address
    
    # Create the address first
    address = Address.objects.create(
        street='123 Main St',
        city='Anytown',
        state='CA',
        postal_code='12345',
        country='USA'
    )
    
    # Create the person
    person = Person.objects.create(
        name='John Doe',
        email='john@example.com',
        phone='555-1234'
    )
    
    # Connect them using the conditional field
    person.address = address
    person.save()
    
    return person


@pytest.fixture
def person_with_vehicle(db):
    """Create a Person with a Vehicle - demonstrates composing lower-level fixtures"""
    from demo_persons.models import Person
    from demo_vehicles.models import Vehicle
    
    # Create the vehicle first
    vehicle = Vehicle.objects.create(
        make='Toyota',
        model='Camry',
        year=2020,
        vehicle_type='car'
    )
    
    # Create the person
    person = Person.objects.create(
        name='Jane Smith',
        email='jane@example.com',
        phone='555-5678'
    )
    
    # Connect them using the conditional field
    person.vehicles.add(vehicle)
    
    return person


@pytest.fixture
def vehicle_with_owner_and_address(db):
    """Create a Vehicle with registered_keeper and registered_address - demonstrates composing lower-level fixtures"""
    from demo_persons.models import Person
    from demo_properties.models import Address
    from demo_vehicles.models import Vehicle
    
    # Create the person
    person = Person.objects.create(
        name='Bob Wilson',
        email='bob@example.com',
        phone='555-9999'
    )
    
    # Create the address
    address = Address.objects.create(
        street='456 Oak Ave',
        city='Somewhere',
        state='NY',
        postal_code='67890',
        country='USA'
    )
    
    # Create the vehicle
    vehicle = Vehicle.objects.create(
        make='Honda',
        model='Civic',
        year=2021,
        vehicle_type='car'
    )
    
    # Connect them using the conditional fields
    if hasattr(vehicle, 'registered_keeper'):
        vehicle.registered_keeper = person
        vehicle.save()
    
    if hasattr(vehicle, 'registered_address'):
        vehicle.registered_address = address
        vehicle.save()
    
    return vehicle


@pytest.fixture
def complete_integration_scenario(db):
    """Create a complete scenario with Person, Address, and Vehicle all connected"""
    from demo_persons.models import Person
    from demo_properties.models import Address
    from demo_vehicles.models import Vehicle
    
    # Create the address
    address = Address.objects.create(
        street='789 Pine St',
        city='Elsewhere',
        state='TX',
        postal_code='11111',
        country='USA'
    )
    
    # Create the person with the address
    person = Person.objects.create(
        name='Alice Johnson',
        email='alice@example.com',
        phone='555-0000'
    )
    person.address = address
    person.save()
    
    # Create the vehicle and assign both person and address
    vehicle = Vehicle.objects.create(
        make='Ford',
        model='Mustang',
        year=2022,
        vehicle_type='car'
    )
    
    # Test conditional fields if available
    if hasattr(vehicle, 'registered_keeper'):
        vehicle.registered_keeper = person
        vehicle.save()
    
    if hasattr(vehicle, 'registered_address'):
        vehicle.registered_address = address
        vehicle.save()
    
    # Add vehicle to person's vehicles
    person.vehicles.add(vehicle)
    
    return {
        'person': person,
        'address': address,
        'vehicle': vehicle
    }


# This file demonstrates how to compose lower-level fixtures at the integration level
# Each fixture shows how to:
# 1. Import models from different packages
# 2. Create instances using the conditional fields
# 3. Return composed objects that can be used in tests
# 4. Handle the fact that conditional fields may or may not be available
