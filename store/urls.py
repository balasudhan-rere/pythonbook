from django.urls import path
from . import views

urlpatterns = [
    # Template URLs
    path('', views.index, name='index'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('cart/', views.cart, name='cart'),
    path('add/', views.add_book, name='add_book'),

    # API URLs
    path('api/books/', views.BookListAPI.as_view(), name='api_books'),
    path('api/books/<int:pk>/', views.BookDetailAPI.as_view(), name='api_book_detail'),
    path('api/orders/', views.CreateOrderAPI.as_view(), name='api_create_order'),
]
