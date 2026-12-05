from django.urls import path
from accounts.views import RegisterView,MyProfileView,UserRoleUpdateView,CustomTokenObtainPairView
from rest_framework_simplejwt.views import TokenRefreshView
from accounts.views import LogoutView

urlpatterns = [
    # User Registration
    path('register/', RegisterView.as_view(), name='register'),
    # JWT Login
    path('login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    # JWT Token Refresh
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', MyProfileView.as_view(), name='my_profile'),
    path( 'users/<int:pk>/role/', UserRoleUpdateView.as_view(), name='user_role_update'),
    path('logout/', LogoutView.as_view(), name='logout'),
] 