from .roles import Roles


def role_context(request):
    roles = set()

    if request.user.is_authenticated:
        roles = set(
            request.user.groups.values_list("name", flat=True)
        )

    return {
        "roles": sorted(roles),
        "can_view_operations": bool(
            roles.intersection({Roles.ADMIN, Roles.RECEPTIONIST})
        ),
        "can_view_quality": Roles.ADMIN in roles,
    }