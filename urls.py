
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('app_prediction.urls')),
    path('accounts/', include('users.urls')), # Add this line
]