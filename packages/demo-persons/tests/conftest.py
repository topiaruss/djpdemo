import pytest


@pytest.fixture
def person_data():
    """Sample data for creating Person instances"""
    return {
        'name': 'John Doe',
        'email': 'john@example.com',
        'phone': '555-1234'
    }


@pytest.fixture
def person(db, person_data):
    """Create a Person instance for testing"""
    from demo_persons.models import Person
    return Person.objects.create(**person_data)


@pytest.fixture
def person_without_contact(db):
    """Create a Person instance without email/phone for testing"""
    from demo_persons.models import Person
    return Person.objects.create(name='Jane Smith')

