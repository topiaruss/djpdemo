import djp

SECRET_KEY = "django-insecure-test-key"
DEBUG = True
ALLOWED_HOSTS = ["*"]

# For independent testing, explicitly register the app
INSTALLED_APPS = [
    'django.contrib.contenttypes',  # Required by django.contrib.auth
    'django.contrib.auth',
    'demo_vehicles.apps.DemoVehiclesConfig',  # Register the app directly
]

MIDDLEWARE = []

ROOT_URLCONF = "tests.test_project.urls"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": "test_vehicles.db",
    }
}

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
    }
]

USE_TZ = True

# Note: We don't call djp.settings() for independent testing
# as we want to test the package in isolation
