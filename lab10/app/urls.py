from django.urls import path
from . import views

urlpatterns = [

    path('', views.notes_page, name='notes'),
    path('delete/<int:id>/', views.delete_note, name='delete_note'),
    path('edit/<int:id>/', views.edit_note, name='edit_note'),

]