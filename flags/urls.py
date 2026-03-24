from django.urls import path
from . import views
urlpatterns = [
    path('', views.FlagListView.as_view()),
    path('<int:pk>/',views.FlagUpdateView.as_view()),
]