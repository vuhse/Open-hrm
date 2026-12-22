from django.urls import path, include
from .view_sets import DepartmentViewSet
from .views import register_view, login_view, logout_view

from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register('departments', DepartmentViewSet)

urlpatterns = [
    path('register/', register_view),
    path('login/', login_view),
    path('logout/', logout_view),

    path('', include(router.urls))
]