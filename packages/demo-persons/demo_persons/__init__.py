import djp


@djp.hookimpl
def installed_apps():
    """Register this app in Django's INSTALLED_APPS"""
    # Return the AppConfig class to enable the ready() method
    return ['demo_persons.apps.DemoPersonsConfig']


@djp.hookimpl
def urlpatterns():
    """Register URL patterns for this app"""
    return []


@djp.hookimpl
def settings(current_settings):
    """Modify Django settings when this app is loaded"""
    pass


@djp.hookimpl
def middleware():
    """Register middleware for this app"""
    return []


@djp.hookimpl
def models():
    """Return models that can be extended by other packages"""
    from .models import Person
    return [Person]
