from django.db import models
from django.contrib.auth.models import User


class Pokupatel(models.Model):
    """Покупатель (Customer) model"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Customer (Покупатель)'
        verbose_name_plural = 'Customers (Покупатели)'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Tovar(models.Model):
    """Товар (Product) model"""
    name = models.CharField(max_length=200)
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    image_url = models.URLField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Product (Товар)'
        verbose_name_plural = 'Products (Товары)'

    def __str__(self):
        return f"{self.brand} {self.model} - {self.name}"


class Zakaz(models.Model):
    """Заказ (Order) model"""
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('processing', 'Processing'),
        ('shipped', 'Shipped'),
        ('delivered', 'Delivered'),
        ('cancelled', 'Cancelled'),
    ]

    customer = models.ForeignKey(Pokupatel, on_delete=models.CASCADE, related_name='orders')
    products = models.ManyToManyField(Tovar, through='ZakazItem')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    shipping_address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Order (Заказ)'
        verbose_name_plural = 'Orders (Заказы)'

    def __str__(self):
        return f"Order #{self.id} - {self.customer}"


class ZakazItem(models.Model):
    """Order Item (Позиция заказа)"""
    order = models.ForeignKey(Zakaz, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Tovar, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = 'Order Item'
        verbose_name_plural = 'Order Items'

    def __str__(self):
        return f"{self.quantity}x {self.product.name}"
