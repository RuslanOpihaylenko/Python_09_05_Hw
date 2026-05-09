from django.urls import path
from . import views

urlpatterns = [
    path('', views.main),
    path('delete/<int:id>/', views.delete_restaurant),
    path('edit/<int:id>/', views.edit_restaurant),
    path('search/', views.search),
]