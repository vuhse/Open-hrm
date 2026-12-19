from rest_framework import serializers
from .models import Department, User


class DepartmentShortSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = ["id", "name"]


class DepartmentSerializer(serializers.ModelSerializer):
    manager_name = serializers.SerializerMethodField()

    class Meta:
        model = Department
        fields = ["id", "name", "manager", "manager_name"]

    def get_manager_name(self, obj: Department) -> str | None:
        if obj.manager:
            return f"{obj.manager.first_name} {obj.manager.last_name}".strip()
        
        return None


class UserSerializer(serializers.ModelSerializer):
    department_info = DepartmentShortSerializer(source="department", read_only=True)

    class Meta:
        model = User
        fields = [
            "id",
            "email",
            "first_name",
            "last_name",
            "phone",
            "avatar",
            "birth_date",
            "role",
            "status",
            "position",
            "department",
            "department_info",
            "manager",
            "hired_at",
            "leave_balance",
            "is_active",
        ]
        
        read_only_fields = ["id", "leave_balance"]