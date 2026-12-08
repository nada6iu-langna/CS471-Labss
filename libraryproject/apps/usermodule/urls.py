from django.urls import path
from . import views

urlpatterns = [
    # Lab 12 - Task 1
    path('register', views.register, name='users.register'),

    # Lab 12 - Task 2
    path('login', views.login_user, name='users.login'),

    # Lab 12 - Task 4
    path('logout', views.logout_user, name='users.logout'),
]