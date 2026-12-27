"""
Setting and clearing the login cookies.

Every view that issues tokens calls set_auth_cookies(); every view that ends a
session calls clear_auth_cookies(). Keeping both here means the cookie
attributes (path, domain, Secure, SameSite) are written in exactly one place.
A browser only deletes a cookie when the delete matches its name, path and
domain, so setting and clearing must use the same values.
"""
from django.conf import settings
from rest_framework_simplejwt.settings import api_settings as jwt_settings


def _attrs(path):
    return {
        "path": path,
        "domain": settings.COOKIE_DOMAIN,
        "secure": settings.COOKIE_SECURE,
        "httponly": True,
        "samesite": settings.AUTH_COOKIE_SAMESITE,
    }


def set_auth_cookies(response, access, refresh=None):
    """Put the access token (and the refresh token, if given) into cookies on the response.

    Both cookies live as long as the refresh token (14 days), the access token inside for
    only 10 minutes. The browser keeps sending the expired access token, and the API answers
    401, which makes the frontend refresh the login. If the cookie went away with the token,
    a logged-in customer's next request would arrive with no login at all. The cart and
    checkout also serve guests, so it would be treated as a guest's: no 401, no refresh, and
    the item would go into a new guest cart instead of the customer's own.
    An expired token is refused anyway, so the longer cookie lets nobody in for longer.
    """
    response.set_cookie(
        settings.AUTH_COOKIE_ACCESS,
        str(access),
        max_age=int(jwt_settings.REFRESH_TOKEN_LIFETIME.total_seconds()),
        **_attrs(settings.AUTH_COOKIE_ACCESS_PATH),
    )
    if refresh is not None:
        response.set_cookie(
            settings.AUTH_COOKIE_REFRESH,
            str(refresh),
            max_age=int(jwt_settings.REFRESH_TOKEN_LIFETIME.total_seconds()),
            **_attrs(settings.AUTH_COOKIE_REFRESH_PATH),
        )
    return response


def clear_auth_cookies(response):
    """Tell the browser to delete both login cookies."""
    for name, path in (
        (settings.AUTH_COOKIE_ACCESS, settings.AUTH_COOKIE_ACCESS_PATH),
        (settings.AUTH_COOKIE_REFRESH, settings.AUTH_COOKIE_REFRESH_PATH),
    ):
        response.delete_cookie(
            name, path=path, domain=settings.COOKIE_DOMAIN, samesite=settings.AUTH_COOKIE_SAMESITE
        )
    return response
