from django.shortcuts import render, get_object_or_404
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Book, Order
from .serializers import BookSerializer, OrderSerializer
from .forms import BookForm
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages

# Template Views
def index(request):
    featured_books = Book.objects.filter(is_sold=False, is_featured=True)
    return render(request, 'store/home.html', {'books': featured_books})

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, 'store/detail.html', {'book': book})

def cart(request):
    return render(request, 'store/cart.html')

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Book added successfully!')
            return redirect('index')
    else:
        form = BookForm()
    return render(request, 'store/add_book.html', {'form': form})

# API Views
class BookListAPI(generics.ListAPIView):
    serializer_class = BookSerializer
    
    def get_queryset(self):
        queryset = Book.objects.filter(is_sold=False)
        if self.request.query_params.get('featured'):
            queryset = queryset.filter(is_featured=True)
        return queryset

class BookDetailAPI(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class CreateOrderAPI(generics.CreateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
