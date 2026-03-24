from django.urls import path
from . import views
urlpatterns = [
   path('',views.KeywordCreateView.as_view())
]