from form_app import views
from django.urls import path

urlpatterns = [
    path('index/', views.MyFormView.as_view())
]