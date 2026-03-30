from django.urls import path
from . import views

app_name = 'prediction_app'

urlpatterns = [
    path('', views.home, name='home'),
    path('predict/', views.predict_activity, name='predict_activity'),
]

