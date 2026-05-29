"""
URL configuration for djangoproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]

from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from product_app import views  # Import từ tên app mới

urlpatterns = [
    path('admin/', admin.site.urls),

    # URL cho Bài 1: Quản lý sách (Trang chủ) [cite: 156]
    path('', views.book_list, name='book_list'),
    path('add-book/', views.add_book, name='add_book'),
    path('expensive-books/', views.expensive_books, name='expensive_books'),

    # URL cho Bài 2: Xác thực tài khoản [cite: 174]
    path('dashboard/', views.dashboard, name='dashboard'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]