from django.urls import path
from . import views

from .views import customTokenObtainPairView, CustomTokenRefreshView, get_users, is_authenticated, register_user, check_username, logout, delete_user, edit_user

# URL patterns for the projectbase app for the Test view
# localhost:8000/api/ will return a JSON response with the message "projectbase API root"
urlpatterns = [
    path('', views.index, name='index'),
    path('token/', customTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('authenticated/', is_authenticated, name='is_authenticated'),
    path('register/', register_user),
    path('users/', get_users, name='get_users'),
    path('checkusername/', check_username, name='check_username'),
    path('logout/', logout, name='logout'),
    path('deleteuser/<int:user_id>/', delete_user, name='delete_user'),
    path('edituser/<int:user_id>/', edit_user, name='edit_user'),
]


