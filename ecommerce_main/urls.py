from django.contrib import admin
from django.urls import path, include  # <-- 1. ADDED "include" HERE

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('store.urls')),   # <-- 2. ADDED THIS WHOLE LINE
]