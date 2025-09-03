import pytest


class TestFixtureComposition:
    """Test how lower-level fixtures can be composed at the integration level"""
    
    def test_person_with_address_fixture(self, person_with_address):
        """Test the person_with_address fixture that combines lower-level fixtures"""
        # The fixture should return a person with an address already connected
        assert person_with_address.name == 'John Doe'
        assert person_with_address.email == 'john@example.com'
        assert person_with_address.address is not None
        assert person_with_address.address.street == '123 Main St'
        assert person_with_address.address.city == 'Anytown'
        assert person_with_address.address.state == 'CA'
        
        # Verify the relationship is bidirectional
        assert person_with_address.address.person_set.first() == person_with_address
    
    def test_person_with_vehicle_fixture(self, person_with_vehicle):
        """Test the person_with_vehicle fixture that combines lower-level fixtures"""
        # The fixture should return a person with a vehicle already connected
        assert person_with_vehicle.name == 'Jane Smith'
        assert person_with_vehicle.email == 'jane@example.com'
        assert person_with_vehicle.vehicles.count() == 1
        
        vehicle = person_with_vehicle.vehicles.first()
        assert vehicle.make == 'Toyota'
        assert vehicle.model == 'Camry'
        assert vehicle.year == 2020
        assert vehicle.vehicle_type == 'car'
    
    def test_vehicle_with_owner_and_address_fixture(self, vehicle_with_owner_and_address):
        """Test the vehicle_with_owner_and_address fixture that combines lower-level fixtures"""
        # The fixture should return a vehicle with owner and address if conditional fields are available
        assert vehicle_with_owner_and_address.make == 'Honda'
        assert vehicle_with_owner_and_address.model == 'Civic'
        assert vehicle_with_owner_and_address.year == 2021
        
        # Check if conditional fields are available and connected
        if hasattr(vehicle_with_owner_and_address, 'registered_keeper'):
            assert vehicle_with_owner_and_address.registered_keeper is not None
            assert vehicle_with_owner_and_address.registered_keeper.name == 'Bob Wilson'
            assert vehicle_with_owner_and_address.registered_keeper.email == 'bob@example.com'
        
        if hasattr(vehicle_with_owner_and_address, 'registered_address'):
            assert vehicle_with_owner_and_address.registered_address is not None
            assert vehicle_with_owner_and_address.registered_address.street == '456 Oak Ave'
            assert vehicle_with_owner_and_address.registered_address.city == 'Somewhere'
    
    def test_complete_integration_scenario_fixture(self, complete_integration_scenario):
        """Test the complete_integration_scenario fixture that combines all lower-level fixtures"""
        # The fixture should return a dictionary with all three objects connected
        person = complete_integration_scenario['person']
        address = complete_integration_scenario['address']
        vehicle = complete_integration_scenario['vehicle']
        
        # Verify all objects are created
        assert person.name == 'Alice Johnson'
        assert address.street == '789 Pine St'
        assert vehicle.make == 'Ford'
        assert vehicle.model == 'Mustang'
        
        # Verify relationships are established
        assert person.address == address
        assert vehicle in person.vehicles.all()
        
        # Check conditional fields if available
        if hasattr(vehicle, 'registered_keeper'):
            assert vehicle.registered_keeper == person
        
        if hasattr(vehicle, 'registered_address'):
            assert vehicle.registered_address == address
    
    def test_fixture_reusability(self, person_with_address, person_with_vehicle):
        """Test that fixtures can be used together and are independent"""
        # Each fixture should be independent
        assert person_with_address.name != person_with_vehicle.name
        assert person_with_address.email != person_with_vehicle.email
        
        # person_with_address should have address but no vehicles
        assert person_with_address.address is not None
        assert person_with_address.vehicles.count() == 0
        
        # person_with_vehicle should have vehicles but no address
        assert person_with_vehicle.vehicles.count() == 1
        assert not hasattr(person_with_vehicle, 'address') or person_with_vehicle.address is None
    
    def test_fixture_database_isolation(self, db, person_with_address):
        """Test that fixtures properly handle database transactions"""
        # The fixture should work within the test database context
        assert person_with_address.pk is not None
        assert person_with_address.address.pk is not None
        
        # Should be able to query the database
        from demo_persons.models import Person
        from demo_properties.models import Address
        
        person_count = Person.objects.count()
        address_count = Address.objects.count()
        
        assert person_count >= 1
        assert address_count >= 1
