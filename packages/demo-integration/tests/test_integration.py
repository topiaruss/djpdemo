import pytest


class TestPackageIntegration:
    """Test integration between all three packages"""
    
    @pytest.mark.django_db
    def test_person_with_address_integration(self, db):
        """Test that Person can have an Address when both packages are available"""
        from demo_persons.models import Person
        from demo_properties.models import Address
        
        # Create an address
        address = Address.objects.create(
            street="123 Main St",
            city="Anytown",
            state="CA",
            postal_code="12345",
            country="USA"
        )
        
        # Create a person and assign the address
        person = Person.objects.create(
            name="John Doe",
            email="john@example.com",
            phone="555-1234"
        )
        
        # The address field should be available due to conditional field addition
        person.address = address
        person.save()
        
        # Verify the relationship works
        person.refresh_from_db()
        assert person.address == address
        assert person.address.street == "123 Main St"
    
    @pytest.mark.django_db
    def test_person_with_vehicle_integration(self, db):
        """Test that Person can have Vehicles when both packages are available"""
        from demo_persons.models import Person
        from demo_vehicles.models import Vehicle
        
        # Create a vehicle
        vehicle = Vehicle.objects.create(
            make="Toyota",
            model="Camry",
            year=2020,
            vehicle_type="car"
        )
        
        # Create a person and assign the vehicle
        person = Person.objects.create(
            name="Jane Smith",
            email="jane@example.com",
            phone="555-5678"
        )
        
        # The vehicles field should be available due to conditional field addition
        person.vehicles.add(vehicle)
        
        # Verify the relationship works
        assert vehicle in person.vehicles.all()
        assert len(person.vehicles.all()) == 1
    
    @pytest.mark.django_db
    def test_vehicle_with_person_and_address_integration(self, db):
        """Test that Vehicle can have registered_keeper and registered_address when all packages are available"""
        from demo_persons.models import Person
        from demo_properties.models import Address
        from demo_vehicles.models import Vehicle
        
        # Create a person
        person = Person.objects.create(
            name="Bob Wilson",
            email="bob@example.com",
            phone="555-9999"
        )
        
        # Create an address
        address = Address.objects.create(
            street="456 Oak Ave",
            city="Somewhere",
            state="NY",
            postal_code="67890",
            country="USA"
        )
        
        # Create a vehicle
        vehicle = Vehicle.objects.create(
            make="Honda",
            model="Civic",
            year=2021,
            vehicle_type="car"
        )
        
        # The conditional fields should be available due to AppConfig.ready()
        if hasattr(vehicle, 'registered_keeper'):
            vehicle.registered_keeper = person
            vehicle.save()
            vehicle.refresh_from_db()
            assert vehicle.registered_keeper == person
            assert vehicle.registered_keeper.name == "Bob Wilson"
        
        if hasattr(vehicle, 'registered_address'):
            vehicle.registered_address = address
            vehicle.save()
            vehicle.refresh_from_db()
            assert vehicle.registered_address == address
            assert vehicle.registered_address.street == "456 Oak Ave"
    
    @pytest.mark.django_db
    def test_complete_integration_scenario(self, db):
        """Test a complete scenario with all three packages working together"""
        from demo_persons.models import Person
        from demo_properties.models import Address
        from demo_vehicles.models import Vehicle
        
        # Create an address
        address = Address.objects.create(
            street="789 Pine St",
            city="Elsewhere",
            state="TX",
            postal_code="11111",
            country="USA"
        )
        
        # Create a person with the address
        person = Person.objects.create(
            name="Alice Johnson",
            email="alice@example.com",
            phone="555-0000"
        )
        person.address = address
        person.save()
        
        # Create a vehicle and assign both person and address
        vehicle = Vehicle.objects.create(
            make="Ford",
            model="Mustang",
            year=2022,
            vehicle_type="car"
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
        
        # Verify all relationships work
        person.refresh_from_db()
        vehicle.refresh_from_db()
        
        assert person.address == address
        assert vehicle in person.vehicles.all()
        
        if hasattr(vehicle, 'registered_keeper'):
            assert vehicle.registered_keeper == person
        
        if hasattr(vehicle, 'registered_address'):
            assert vehicle.registered_address == address
    
    @pytest.mark.django_db
    def test_all_packages_available(self, db):
        """Test that all packages are available and their models can be imported"""
        from demo_persons.models import Person
        from demo_properties.models import Address
        from demo_vehicles.models import Vehicle
        
        # Verify all models can be imported and have expected fields
        assert Person is not None
        assert Address is not None
        assert Vehicle is not None
        
        # Check that conditional fields are available
        assert hasattr(Person, 'address')
        assert hasattr(Person, 'vehicles')
        assert hasattr(Vehicle, 'registered_keeper')
        assert hasattr(Vehicle, 'registered_address')
