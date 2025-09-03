import pytest


@pytest.fixture
def vehicle_data():
    """Sample data for creating Vehicle instances"""
    return {
        'make': 'Toyota',
        'model': 'Camry',
        'year': 2020,
        'vehicle_type': 'car',
        'color': 'Blue',
        'license_plate': 'ABC123'
    }


@pytest.fixture
def vehicle(db, vehicle_data):
    """Create a Vehicle instance for testing"""
    from demo_vehicles.models import Vehicle
    return Vehicle.objects.create(**vehicle_data)


@pytest.fixture
def vehicle_without_optional_fields(db):
    """Create a Vehicle instance without optional fields"""
    from demo_vehicles.models import Vehicle
    return Vehicle.objects.create(
        make='Honda',
        model='Civic',
        year=2019,
        vehicle_type='car'
    )


@pytest.fixture
def multiple_vehicles(db):
    """Create multiple Vehicle instances for testing different types"""
    from demo_vehicles.models import Vehicle
    
    vehicles = [
        {
            'make': 'Toyota',
            'model': 'Camry',
            'year': 2020,
            'vehicle_type': 'car',
            'color': 'Blue'
        },
        {
            'make': 'Ford',
            'model': 'F-150',
            'year': 2021,
            'vehicle_type': 'truck',
            'color': 'Red'
        },
        {
            'make': 'Harley-Davidson',
            'model': 'Sportster',
            'year': 2019,
            'vehicle_type': 'motorcycle',
            'color': 'Black'
        }
    ]
    
    return [Vehicle.objects.create(**data) for data in vehicles]


@pytest.fixture
def vehicle_types():
    """Return all available vehicle types"""
    from demo_vehicles.models import Vehicle
    return [choice[0] for choice in Vehicle.VEHICLE_TYPES]

