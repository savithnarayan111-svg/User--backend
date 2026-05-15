from django.contrib import admin
from django.urls import include, path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/admin/', include('AdminApp.urls')),
    path('api/user/', include('UserApp.urls')),

    # JWT
    # path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('api/token/refresh/',TokenRefreshView.as_view(),name='token_refresh'),
]
