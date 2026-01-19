from rest_framework import serializers
from .models import Book, Order, OrderItem

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

class OrderItemSerializer(serializers.ModelSerializer):
    book_title = serializers.ReadOnlyField(source='book.title')
    
    class Meta:
        model = OrderItem
        fields = ['book', 'book_title', 'price']

class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)
    book_ids = serializers.ListField(
        child=serializers.IntegerField(), write_only=True
    )

    class Meta:
        model = Order
        fields = ['id', 'customer_name', 'customer_email', 'customer_address', 'created_at', 'total_amount', 'items', 'book_ids']

    def create(self, validated_data):
        book_ids = validated_data.pop('book_ids')
        order = Order.objects.create(**validated_data)
        
        total = 0
        for book_id in book_ids:
            try:
                book = Book.objects.get(id=book_id, is_sold=False)
                item = OrderItem.objects.create(order=order, book=book, price=book.price)
                book.is_sold = True
                book.save()
                total += book.price
            except Book.DoesNotExist:
                continue
        
        order.total_amount = total
        order.save()
        return order
