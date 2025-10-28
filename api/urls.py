from django.urls import path
from . import views

urlpatterns = [
    path('', views.dataset_table, name='dataset_table'),
    path('upload/', views.upload_dataset, name='upload_dataset'),
]