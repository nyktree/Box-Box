from accounts.permissions import ROLE_ADMIN, ROLE_MECHANIC, user_has_role


def restrict_orders_to_user(queryset, user):
    """Limita mecânicos às ordens atribuídas a eles."""
    if (
        user.is_authenticated
        and not user.is_superuser
        and not user_has_role(user, ROLE_ADMIN)
        and user_has_role(user, ROLE_MECHANIC)
    ):
        return queryset.filter(mechanic=user)
    return queryset
