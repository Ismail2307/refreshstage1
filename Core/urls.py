from django.urls import path
from . import views


urlpatterns = [
    path("", views.display_notes, name="notes"),
    path("create/", views.create_note, name="create_note"),
    path("<int:pk>/delete", views.delete_notes, name="delete_shi")
]