from django.urls import path
from studentpre import views
from studentpre.views import home,candidate_details
# from studentpre.views import home

urlpatterns = [
    path('', views.home, name='home'),
    path('candidate/<str:pk>/', candidate_details, name='candidate_details'),
]