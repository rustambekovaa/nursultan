from django.urls import path
from . import views

urlpatterns = [
    path('',views.home , name = 'home'),
    path('detail/',views.detail , name = 'detail'),
    path('cloth_create/',views.cloth_create, name = 'cloth_create'),
    path('cloth_delete/<int:id>/', views.cloth_delete, name = 'cloth_delete'),
    path('cloth_update/<int:id>/', views.cloth_update, name = 'cloth_update'),
    
]