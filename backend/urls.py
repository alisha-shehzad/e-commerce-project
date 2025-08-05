from django.contrib import admin
from django.urls import path, include 

# 👇 Add these two imports
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('shop.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # 🔐 Login/Logout URL
       path('api/', include('shop.urls')),
         
]

# 👇 This will serve media files like uploaded images during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

  
