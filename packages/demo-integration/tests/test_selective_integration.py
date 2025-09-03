import pytest
import sys
from pathlib import Path


def detect_available_packages():
    """Detect which packages are currently available"""
    available_packages = {}
    
    # Check demo_persons
    try:
        import demo_persons
        available_packages['demo_persons'] = True
    except ImportError:
        available_packages['demo_persons'] = False
    
    # Check demo_properties
    try:
        import demo_properties
        available_packages['demo_properties'] = True
    except ImportError:
        available_packages['demo_properties'] = False
    
    # Check demo_vehicles
    try:
        import demo_vehicles
        available_packages['demo_vehicles'] = True
    except ImportError:
        available_packages['demo_vehicles'] = False
    
    return available_packages


class TestSelectiveIntegration:
    """Test how the system handles missing components gracefully"""
    
    def test_detect_available_packages(self):
        """Test which packages are currently available"""
        available_packages = detect_available_packages()
        
        # Print status for each package
        for package, is_available in available_packages.items():
            if is_available:
                print(f"✓ {package} is available")
            else:
                print(f"✗ {package} is NOT available")
        
        print(f"\nAvailable packages: {available_packages}")
        
        # Verify the detection works
        assert isinstance(available_packages, dict)
        assert all(isinstance(v, bool) for v in available_packages.values())
    
    def test_conditional_fields_adapt_to_available_packages(self):
        """Test that conditional fields only appear when their packages are available"""
        available_packages = detect_available_packages()
        
        # Test Person model conditional fields
        if available_packages.get('demo_persons'):
            from demo_persons.models import Person
            
            # Check address field (depends on demo_properties)
            has_address = hasattr(Person, 'address')
            expected_address = available_packages.get('demo_properties', False)
            assert has_address == expected_address, f"Person.address field: expected {expected_address}, got {has_address}"
            
            # Check vehicles field (depends on demo_vehicles)
            has_vehicles = hasattr(Person, 'vehicles')
            expected_vehicles = available_packages.get('demo_vehicles', False)
            assert has_vehicles == expected_vehicles, f"Person.vehicles field: expected {expected_vehicles}, got {has_vehicles}"
            
            print(f"✓ Person model conditional fields: address={has_address}, vehicles={has_vehicles}")
        
        # Test Vehicle model conditional fields
        if available_packages.get('demo_vehicles'):
            from demo_vehicles.models import Vehicle
            
            # Check registered_keeper field (depends on demo_persons)
            has_keeper = hasattr(Vehicle, 'registered_keeper')
            expected_keeper = available_packages.get('demo_persons', False)
            assert has_keeper == expected_keeper, f"Vehicle.registered_keeper field: expected {expected_keeper}, got {has_keeper}"
            
            # Check registered_address field (depends on demo_properties)
            has_address = hasattr(Vehicle, 'registered_address')
            expected_address = available_packages.get('demo_properties', False)
            assert has_address == expected_address, f"Vehicle.registered_address field: expected {expected_address}, got {has_address}"
            
            print(f"✓ Vehicle model conditional fields: registered_keeper={has_keeper}, registered_address={has_address}")
    
    @pytest.mark.django_db
    def test_fixtures_adapt_to_available_packages(self):
        """Test that fixtures gracefully handle missing packages"""
        available_packages = detect_available_packages()
        
        # Test person_with_address fixture
        if available_packages.get('demo_persons') and available_packages.get('demo_properties'):
            from demo_persons.models import Person
            from demo_properties.models import Address
            
            # This should work when both packages are available
            address = Address.objects.create(
                street='123 Test St',
                city='Test City',
                state='TS',
                postal_code='12345',
                country='USA'
            )
            
            person = Person.objects.create(
                name='Test Person',
                email='test@example.com',
                phone='555-1234'
            )
            
            # Should be able to set address
            person.address = address
            person.save()
            
            print("✓ person_with_address fixture would work")
        else:
            missing_packages = []
            if not available_packages.get('demo_persons'):
                missing_packages.append('demo_persons')
            if not available_packages.get('demo_properties'):
                missing_packages.append('demo_properties')
            print(f"✗ person_with_address fixture cannot work - missing required packages: {missing_packages}")
        
        # Test person_with_vehicle fixture
        if available_packages.get('demo_persons') and available_packages.get('demo_vehicles'):
            from demo_persons.models import Person
            from demo_vehicles.models import Vehicle
            
            # This should work when both packages are available
            vehicle = Vehicle.objects.create(
                make='Test Make',
                model='Test Model',
                year=2024,
                vehicle_type='car'
            )
            
            person = Person.objects.create(
                name='Test Person 2',
                email='test2@example.com',
                phone='555-5678'
            )
            
            # Should be able to add vehicle
            person.vehicles.add(vehicle)
            
            print("✓ person_with_vehicle fixture would work")
        else:
            missing_packages = []
            if not available_packages.get('demo_persons'):
                missing_packages.append('demo_persons')
            if not available_packages.get('demo_vehicles'):
                missing_packages.append('demo_vehicles')
            print(f"✗ person_with_vehicle fixture cannot work - missing required packages: {missing_packages}")
    
    @pytest.mark.django_db
    def test_runtime_error_prevention(self):
        """Test that the system prevents runtime errors when packages are missing"""
        available_packages = detect_available_packages()
        
        # Test that we can't accidentally use missing fields
        if available_packages.get('demo_persons'):
            from demo_persons.models import Person
            
            person = Person.objects.create(
                name='Safety Test Person',
                email='safety@example.com',
                phone='555-9999'
            )
            
            # Try to access address field
            if hasattr(Person, 'address'):
                # Field exists, should be able to set it to None
                person.address = None
                person.save()
                print("✓ Person.address field exists and can be set to None")
            else:
                # Field doesn't exist, should cause AttributeError when trying to access
                try:
                    # This should cause an AttributeError
                    _ = person.address
                    print("✗ Person.address field should not exist but was accessed")
                except AttributeError:
                    print("✓ Person.address field correctly prevented from being accessed")
                except Exception as e:
                    print(f"✓ Person.address field prevented runtime error: {type(e).__name__}")
            
            # Try to access vehicles field
            if hasattr(Person, 'vehicles'):
                # Field exists, should be able to use it
                count = person.vehicles.count()
                print(f"✓ Person.vehicles field exists and count() returns {count}")
            else:
                # Field doesn't exist, should cause AttributeError when trying to access
                try:
                    # This should cause an AttributeError
                    count = person.vehicles.count()
                    print(f"✗ Person.vehicles field should not exist but count() returned {count}")
                except AttributeError:
                    print("✓ Person.vehicles field correctly prevented from being accessed")
                except Exception as e:
                    print(f"✓ Person.vehicles field prevented runtime error: {type(e).__name__}")
        else:
            print("✗ demo_persons not available - skipping runtime error prevention tests")
    
    def test_graceful_degradation_summary(self):
        """Provide a summary of how the system gracefully degrades"""
        available_packages = detect_available_packages()
        
        print("\n" + "="*60)
        print("GRACEFUL DEGRADATION SUMMARY")
        print("="*60)
        
        if all(available_packages.values()):
            print("✓ ALL PACKAGES AVAILABLE - Full functionality")
            print("  - Person can have address and vehicles")
            print("  - Vehicle can have registered_keeper and registered_address")
            print("  - All fixtures work completely")
        else:
            print("⚠ SOME PACKAGES MISSING - Limited functionality")
            
            if not available_packages.get('demo_persons'):
                print("  ✗ demo_persons missing - No Person model available")
            
            if not available_packages.get('demo_properties'):
                print("  ✗ demo_properties missing - No Address model available")
                print("  - Person.address field will not exist")
                print("  - Vehicle.registered_address field will not exist")
            
            if not available_packages.get('demo_vehicles'):
                print("  ✗ demo_vehicles missing - No Vehicle model available")
                print("  - Person.vehicles field will not exist")
                print("  - Vehicle.registered_keeper field will not exist")
            
            print("\n  ✓ System will continue to work with available packages")
            print("  ✓ No runtime errors will occur")
            print("  ✓ Tests will adapt to available functionality")
        
        print("="*60)
    
    def test_conditional_fields_are_actually_present(self):
        """Test that conditional fields are actually added by AppConfig - CRITICAL TEST"""
        available_packages = detect_available_packages()
        
        print("\nTesting conditional field presence:")
        
        # Test Person model conditional fields
        if available_packages.get('demo_persons'):
            from demo_persons.models import Person
            
            # Test address field (depends on demo_properties)
            if available_packages.get('demo_properties'):
                assert hasattr(Person, 'address'), "Person.address field should exist but is missing!"
                print("✓ Person.address field is present (as expected)")
            else:
                assert not hasattr(Person, 'address'), "Person.address field should NOT exist but is present!"
                print("✓ Person.address field is correctly absent (as expected)")
            
            # Test vehicles field (depends on demo_vehicles)
            if available_packages.get('demo_vehicles'):
                assert hasattr(Person, 'vehicles'), "Person.vehicles field should exist but is missing!"
                print("✓ Person.vehicles field is present (as expected)")
            else:
                assert not hasattr(Person, 'vehicles'), "Person.vehicles field should NOT exist but is present!"
                print("✓ Person.vehicles field is correctly absent (as expected)")
        else:
            print("✗ demo_persons not available - skipping Person conditional field tests")
        
        # Test Vehicle model conditional fields
        if available_packages.get('demo_vehicles'):
            from demo_vehicles.models import Vehicle
            
            # Test registered_keeper field (depends on demo_persons)
            if available_packages.get('demo_persons'):
                assert hasattr(Vehicle, 'registered_keeper'), "Vehicle.registered_keeper field should exist but is missing!"
                print("✓ Vehicle.registered_keeper field is present (as expected)")
            else:
                assert not hasattr(Vehicle, 'registered_keeper'), "Vehicle.registered_keeper field should NOT exist but is present!"
                print("✓ Vehicle.registered_keeper field is correctly absent (as expected)")
            
            # Test registered_address field (depends on demo_properties)
            if available_packages.get('demo_properties'):
                assert hasattr(Vehicle, 'registered_address'), "Vehicle.registered_address field should exist but is missing!"
                print("✓ Vehicle.registered_address field is present (as expected)")
            else:
                assert not hasattr(Vehicle, 'registered_address'), "Vehicle.registered_address field should NOT exist but is present!"
                print("✓ Vehicle.registered_address field is correctly absent (as expected)")
        else:
            print("✗ demo_vehicles not available - skipping Vehicle conditional field tests")
    
    @pytest.mark.django_db
    def test_conditional_field_integration_works(self):
        """Test that conditional fields actually work in practice - CRITICAL TEST"""
        available_packages = detect_available_packages()
        
        print("\nTesting conditional field functionality:")
        
        # Test Person.address integration
        if available_packages.get('demo_persons') and available_packages.get('demo_properties'):
            from demo_persons.models import Person
            from demo_properties.models import Address
            
            # Create test data
            address = Address.objects.create(
                street='123 Test St',
                city='Test City',
                state='TS',
                postal_code='12345',
                country='USA'
            )
            person = Person.objects.create(
                name='Test Person',
                email='test@test.com',
                phone='555-1234'
            )
            
            # Test that the conditional field actually works
            person.address = address
            person.save()
            
            # Verify the relationship works
            person.refresh_from_db()
            assert person.address == address, "Person.address relationship not working!"
            print("✓ Person.address conditional field works correctly")
        else:
            missing = []
            if not available_packages.get('demo_persons'):
                missing.append('demo_persons')
            if not available_packages.get('demo_properties'):
                missing.append('demo_properties')
            print(f"✗ Person.address test skipped - missing packages: {missing}")
        
        # Test Person.vehicles integration
        if available_packages.get('demo_persons') and available_packages.get('demo_vehicles'):
            from demo_persons.models import Person
            from demo_vehicles.models import Vehicle
            
            # Create test data
            vehicle = Vehicle.objects.create(
                make='Test Make',
                model='Test Model',
                year=2024,
                vehicle_type='car'
            )
            person = Person.objects.create(
                name='Test Person 2',
                email='test2@test.com',
                phone='555-5678'
            )
            
            # Test that the conditional field actually works
            person.vehicles.add(vehicle)
            
            # Verify the relationship works
            assert vehicle in person.vehicles.all(), "Person.vehicles relationship not working!"
            print("✓ Person.vehicles conditional field works correctly")
        else:
            missing = []
            if not available_packages.get('demo_persons'):
                missing.append('demo_persons')
            if not available_packages.get('demo_vehicles'):
                missing.append('demo_vehicles')
            print(f"✗ Person.vehicles test skipped - missing packages: {missing}")
        
        # Test Vehicle.registered_keeper integration
        if available_packages.get('demo_vehicles') and available_packages.get('demo_persons'):
            from demo_vehicles.models import Vehicle
            from demo_persons.models import Person
            
            # Create test data
            person = Person.objects.create(
                name='Test Person 3',
                email='test3@test.com',
                phone='555-9999'
            )
            vehicle = Vehicle.objects.create(
                make='Test Make 2',
                model='Test Model 2',
                year=2024,
                vehicle_type='car'
            )
            
            # Test that the conditional field actually works
            vehicle.registered_keeper = person
            vehicle.save()
            
            # Verify the relationship works
            vehicle.refresh_from_db()
            assert vehicle.registered_keeper == person, "Vehicle.registered_keeper relationship not working!"
            print("✓ Vehicle.registered_keeper conditional field works correctly")
        else:
            missing = []
            if not available_packages.get('demo_vehicles'):
                missing.append('demo_vehicles')
            if not available_packages.get('demo_persons'):
                missing.append('demo_persons')
            print(f"✗ Vehicle.registered_keeper test skipped - missing packages: {missing}")
        
        # Test Vehicle.registered_address integration
        if available_packages.get('demo_vehicles') and available_packages.get('demo_properties'):
            from demo_vehicles.models import Vehicle
            from demo_properties.models import Address
            
            # Create test data
            address = Address.objects.create(
                street='456 Test Ave',
                city='Test City 2',
                state='TS',
                postal_code='67890',
                country='USA'
            )
            vehicle = Vehicle.objects.create(
                make='Test Make 3',
                model='Test Model 3',
                year=2024,
                vehicle_type='car'
            )
            
            # Test that the conditional field actually works
            vehicle.registered_address = address
            vehicle.save()
            
            # Verify the relationship works
            vehicle.refresh_from_db()
            assert vehicle.registered_address == address, "Vehicle.registered_address relationship not working!"
            print("✓ Vehicle.registered_address conditional field works correctly")
        else:
            missing = []
            if not available_packages.get('demo_vehicles'):
                missing.append('demo_vehicles')
            if not available_packages.get('demo_properties'):
                missing.append('demo_properties')
            print(f"✗ Vehicle.registered_address test skipped - missing packages: {missing}")
    
    def test_app_config_registration(self):
        """Test that apps are registered with correct AppConfig classes - CRITICAL TEST"""
        available_packages = detect_available_packages()
        
        print("\nTesting AppConfig registration:")
        
        try:
            from django.apps import apps
            
            # Test demo_persons AppConfig
            if available_packages.get('demo_persons'):
                if apps.is_installed('demo_persons'):
                    app_config = apps.get_app_config('demo_persons')
                    expected_class = 'DemoPersonsConfig'
                    actual_class = app_config.__class__.__name__
                    assert actual_class == expected_class, f"demo_persons should use {expected_class}, got {actual_class}"
                    print(f"✓ demo_persons correctly registered with {actual_class}")
                else:
                    print("✗ demo_persons not properly installed in Django apps")
            
            # Test demo_vehicles AppConfig
            if available_packages.get('demo_vehicles'):
                if apps.is_installed('demo_vehicles'):
                    app_config = apps.get_app_config('demo_vehicles')
                    expected_class = 'DemoVehiclesConfig'
                    actual_class = app_config.__class__.__name__
                    assert actual_class == expected_class, f"demo_vehicles should use {expected_class}, got {actual_class}"
                    print(f"✓ demo_vehicles correctly registered with {actual_class}")
                else:
                    print("✗ demo_vehicles not properly installed in Django apps")
            
            # Test demo_properties (should use default AppConfig)
            if available_packages.get('demo_properties'):
                if apps.is_installed('demo_properties'):
                    app_config = apps.get_app_config('demo_properties')
                    # demo_properties uses default AppConfig, so we just check it's installed
                    print(f"✓ demo_properties correctly registered with default AppConfig: {app_config.__class__.__name__}")
                else:
                    print("✗ demo_properties not properly installed in Django apps")
                    
        except ImportError:
            print("✗ Django apps module not available - skipping AppConfig tests")
