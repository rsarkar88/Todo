from django.contrib import admin
from django.urls import path
from app.views import *


urlpatterns = [
    path('', home,name="homepage"),
    path('login/', user_login, name="login"),
    path('signup/', user_register, name="signup"),
    path('logout/', user_logout, name="logout"),
    path('add-todo/', add_todo),
    path('delete-todo/<int:id>',delete_todo),
    path('change-status/<int:id>/<str:status>/', change_todo),
]
