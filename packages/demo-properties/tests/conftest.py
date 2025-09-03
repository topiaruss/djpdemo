import pytest


@pytest.fixture
def address_data():
    """Sample data for creating Address instances"""
    return {
        'street': '123 Main St',
        'city': 'Anytown',
        'state': 'CA',
        'postal_code': '12345',
        'country': 'USA'
    }


@pytest.fixture
def address(db, address_data):
    """Create an Address instance for testing"""
    from demo_properties.models import Address
    return Address.objects.create(**address_data)


@pytest.fixture
def address_without_country(db):
    """Create an Address instance without country (uses default)"""
    from demo_properties.models import Address
    return Address.objects.create(
        street='456 Oak Ave',
        city='Somewhere',
        state='NY',
        postal_code='67890'
    )


@pytest.fixture
def multiple_addresses(db, address_data):
    """Create multiple Address instances for testing"""
    from demo_properties.models import Address
    
    addresses = []
    cities = ['Anytown', 'Somewhere', 'Nowhere']
    
    for i, city in enumerate(cities):
        data = address_data.copy()
        data['street'] = f'{100 + i} Main St'
        data['city'] = city
        data['postal_code'] = f'{10000 + i}'
        addresses.append(Address.objects.create(**data))
    
    return addresses


