from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('items/add/', views.add_item, name='add_item'),

    path('items/edit/<int:id>/', views.edit_item, name='edit_item'),

    path('items/delete/<int:id>/', views.delete_item, name='delete_item'),
]