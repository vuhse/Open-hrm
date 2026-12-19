from django.contrib.auth.models import BaseUserManager
from .models import User

class UserManager(BaseUserManager):
    def create_user(self, email: str, password: str, **extra_fields):
        if not email or not password:
            return ValueError("Fill all fields")

        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self.db)
        return user

    def create_superuser(self, email: str, password: str, **extra_fields):
            extra_fields.setdefault("role", User.Role.ADMIN)
            extra_fields.setdefault("is_staff", True)
            extra_fields.setdefault("is_active", True)
            return self.create_user(email, password, **extra_fields)