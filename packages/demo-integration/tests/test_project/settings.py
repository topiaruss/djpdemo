import djp
import sys
from pathlib import Path

# Compute the repository root by looking for common indicators
def find_repo_root():
    """Find the repository root by looking for common indicators"""
    current = Path(__file__).resolve()
    
    # Walk up the directory tree looking for indicators of the repo root
    while current != current.parent:
        # Check for common repo root indicators
        if (current / ".git").exists():
            return current
        if (current / "pyproject.toml").exists() and (current / "packages").exists():
            return current
        current = current.parent
    
    # Fallback: assume we're in the packages subdirectory
    return current.parent

# Find the repository root and add demo packages to Python path
repo_root = find_repo_root()
packages_dir = repo_root / "packages"

# Add demo packages to Python path
sys.path.insert(0, str(packages_dir / "demo-persons"))
sys.path.insert(0, str(packages_dir / "demo-properties"))
sys.path.insert(0, str(packages_dir / "demo-vehicles"))

SECRET_KEY = "django-insecure-test-key"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# Register the demo apps first so DJP can find them
INSTALLED_APPS = [
    'django.contrib.contenttypes',  # Required by django.contrib.auth
    'django.contrib.auth',
    'demo_persons.apps.DemoPersonsConfig',  # Custom AppConfig for conditional fields
    'demo_properties',  # Standard app registration
    'demo_vehicles.apps.DemoVehiclesConfig',  # Custom AppConfig for conditional fields
]

MIDDLEWARE = []

ROOT_URLCONF = "tests.test_project.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "test_integration.db",
    }
}

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]

USE_TZ = True

djp.settings(globals())
