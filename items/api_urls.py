from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import ItemViewSet

router = DefaultRouter()

router.register('items', ItemViewSet, basename='items')

urlpatterns = [
    path('', include(router.urls)),
]