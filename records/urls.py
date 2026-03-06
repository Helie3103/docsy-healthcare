from django.urls import path
from . import views

urlpatterns = [
    path('upload/', views.upload_record, name='upload_record'),
    path('my/', views.my_records, name='my_records'),
    path('<int:record_id>/edit/', views.edit_record, name='edit_record'),
    path('<int:record_id>/delete/', views.delete_record, name='delete_record'),
    path('<int:record_id>/download/', views.download_record, name='download_record'),
]