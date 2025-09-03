import djp
import sys
import os
from pathlib import Path

def find_repo_root():
    """Find the repository root directory"""
    current = Path(__file__).resolve()
    while current != current.parent:
        if (current / ".git").exists():
            return current
        if (current / "pyproject.toml").exists() and (current / "packages").exists():
            return current
        current = current.parent
    return current.parent

def setup_selective_packages(exclude_packages=None):
    """Setup packages with selective exclusions for testing graceful degradation"""
    if exclude_packages is None:
        exclude_packages = []
    
    repo_root = find_repo_root()
    packages_dir = repo_root / "packages"
    
    # Get the list of packages to include
    all_packages = ['demo-persons', 'demo-properties', 'demo-vehicles']
    include_packages = [pkg for pkg in all_packages if pkg not in exclude_packages]
    
    print(f"Setting up packages: {include_packages}")
    if exclude_packages:
        print(f"Excluding packages: {exclude_packages}")
    
    # Add only the included packages to sys.path
    for package in include_packages:
        package_path = packages_dir / package
        if package_path.exists():
            sys.path.insert(0, str(package_path))
            print(f"✓ Added {package} to sys.path")
        else:
            print(f"✗ Package {package} not found at {package_path}")
    
    return include_packages

# Check if we should exclude packages based on environment variable
exclude_env = os.environ.get('EXCLUDE_PACKAGES', '')
exclude_packages = [pkg.strip() for pkg in exclude_env.split(',') if pkg.strip()]

# Setup packages with exclusions
available_packages = setup_selective_packages(exclude_packages)

# Django settings
SECRET_KEY = "django-insecure-test-key"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# Build INSTALLED_APPS based on available packages
INSTALLED_APPS = [
    'django.contrib.contenttypes',  # Required by django.contrib.auth
    'django.contrib.auth',
]

# Add available packages to INSTALLED_APPS
if 'demo-persons' in available_packages:
    INSTALLED_APPS.append('demo_persons.apps.DemoPersonsConfig')
    print("✓ Added demo_persons to INSTALLED_APPS")

if 'demo-properties' in available_packages:
    INSTALLED_APPS.append('demo_properties')
    print("✓ Added demo_properties to INSTALLED_APPS")

if 'demo-vehicles' in available_packages:
    INSTALLED_APPS.append('demo_vehicles.apps.DemoVehiclesConfig')
    print("✓ Added demo_vehicles to INSTALLED_APPS")

print(f"Final INSTALLED_APPS: {INSTALLED_APPS}")

MIDDLEWARE = []

ROOT_URLCONF = "tests.test_project.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "test_selective_integration.db",
    }
}

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]

USE_TZ = True

# Apply DJP settings
djp.settings(globals())

print(f"\nSelective integration test environment ready with {len(available_packages)} packages")
print(f"Available packages: {available_packages}")
