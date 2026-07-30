from django.urls import path

from common import views

urlpatterns = [
    path('', views.home, name='dev-home'),
    path('dev/auth/', views.auth_page, name='dev-auth'),
    path('dev/users/', views.users_page, name='dev-users'),
    path('dev/ai/', views.ai_page, name='dev-ai'),
    path('dev/<slug:resource>/', views.resource_page, name='dev-resource'),
]
