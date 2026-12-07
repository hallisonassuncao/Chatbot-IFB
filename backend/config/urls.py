from django.contrib import admin
from django.urls import path
from chatbot import views
urlpatterns=[path('',views.home),path('api/chat/',views.chat),path('admin/',admin.site.urls)]
