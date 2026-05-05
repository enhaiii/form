from form_app import views
from django.urls import path

urlpatterns = [
    path('main/', views.MyBookFormView.as_view(), name="book-form")
]