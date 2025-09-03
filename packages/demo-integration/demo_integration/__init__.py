# Demo Integration Package
# This package demonstrates how independent demo packages can work together

import djp


@djp.hookimpl
def installed_apps():
    """Register all demo apps in Django's INSTALLED_APPS"""
    return [
        'demo_persons',
        'demo_properties', 
        'demo_vehicles',
    ]


@djp.hookimpl
def urlpatterns():
    """Register URL patterns for integration"""
    return []


@djp.hookimpl
def settings(current_settings):
    """Modify Django settings for integration"""
    pass


@djp.hookimpl
def middleware():
    """Register middleware for integration"""
    return []


@djp.hookimpl
def models():
    """Return models that can be extended by other packages"""
    # This package doesn't define new models, just integrates existing ones
    return []

