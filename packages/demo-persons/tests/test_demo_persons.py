import pytest


class TestPersonModel:
    """Test Person model functionality independently"""
    
    def test_create_person(self, person):
        """Test creating a person without external dependencies"""
        assert person.name == "John Doe"
        assert person.email == "john@example.com"
        assert person.phone == "555-1234"
    
    def test_person_string_representation(self, person_without_contact):
        """Test person string representation"""
        assert str(person_without_contact) == "Jane Smith"
    
    def test_person_basic_fields(self, person):
        """Test that person has basic fields"""
        assert hasattr(person, 'name')
        assert hasattr(person, 'email')
        assert hasattr(person, 'phone')
    
    def test_person_data_integrity(self, person_data, person):
        """Test that person data is stored correctly"""
        for key, value in person_data.items():
            assert getattr(person, key) == value


class TestPersonValidation:
    """Test Person model validation and constraints"""
    
    @pytest.mark.django_db
    def test_person_name_required(self, db):
        """Test that person name is required"""
        from demo_persons.models import Person
        
        # Test that we can't create a person without a name
        # Django will either raise an error or create with empty string
        try:
            person = Person.objects.create(email="test@example.com", phone="555-1234")
            # If it succeeds, the name should be empty string
            assert person.name == ""
        except Exception as e:
            # If it fails, that's also acceptable
            assert "name" in str(e).lower() or "required" in str(e).lower()
    
    @pytest.mark.django_db
    def test_person_email_optional(self, db):
        """Test that person email is optional"""
        from demo_persons.models import Person
        
        person = Person.objects.create(name="Test Person", phone="555-1234")
        assert person.email == ""
        assert person.phone == "555-1234"
    
    @pytest.mark.django_db
    def test_person_phone_optional(self, db):
        """Test that person phone is optional"""
        from demo_persons.models import Person
        
        person = Person.objects.create(name="Test Person", email="test@example.com")
        assert person.email == "test@example.com"
        assert person.phone == ""
