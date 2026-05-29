from django.shortcuts import render, redirect
from .models import Book
from django.contrib.auth.decorators import login_required
# Create your views here.

# --- EXERCISE 1: TÁCH RIÊNG CÁC TÍNH NĂNG ---

# 1. Trang hiển thị tất cả sách và đếm số lượng
def book_list(request):
    books = Book.objects.all()
    total_books = books.count()
    return render(request, 'book_list.html', {'books': books, 'total_books': total_books})

# 2. Trang thêm sách mới
def add_book(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')
        price = request.POST.get('price')
        Book.objects.create(title=title, author=author, price=price)
        return redirect('book_list') # Thêm xong quay về trang danh sách
    return render(request, 'add_book.html')

# 3. Trang hiển thị sách đắt tiền (>100)
def expensive_books(request):
    books_gt_100 = Book.objects.filter(price__gt=100)
    return render(request, 'expensive_books.html', {'books': books_gt_100})

# --- EXERCISE 2: TRANG DASHBOARD BẢO MẬT (Giữ nguyên) ---
@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')