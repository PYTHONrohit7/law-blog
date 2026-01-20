from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/<str:username>/', views.profile_view, name='profile'),
    path('request-author/', views.request_author_upgrade, name='request_author'),
    path('upgrade-status/', views.upgrade_status_view, name='upgrade_status'),
]
