from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Assessment: 1  Question: 1 Project Initialization & URL Configuration
    path('admin/', admin.site.urls),
    path('accounts/', include('django.contrib.auth.urls')),

    # Assessment: 5  Question: 1 Django Authentication URLs
    path('', include('myapp.urls')),
]