from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied


def role_required(*allowed_roles):

    def decorator(view_func):

        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            authorized = request.user.groups.filter(
                name__in=allowed_roles
            ).exists()

            if not authorized:
                raise PermissionDenied(
                    "You are not authorized to perform this operation."
                )

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator