from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('scan/', include('content.urls')),
    path('flags/', include('flags.urls')),
    path('keywords/', include('keywords.urls')),
]
