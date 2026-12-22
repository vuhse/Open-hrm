from rest_framework.permissions import BasePermission
from .models import User

class IsHRorAdmin(BasePermission):
    def has_permission(self, request, view):
        user = getattr(request, "user", None)
        return bool(
            user
            and user.is_authenticated
            and user.is_active
            and user.role in {User.Role.ADMIN, User.Role.HR}
        )