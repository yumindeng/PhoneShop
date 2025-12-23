from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from . import api_views

# REST API Router
router = DefaultRouter()
router.register(r'products', api_views.TovarViewSet)
router.register(r'customers', api_views.PokupatelViewSet)
router.register(r'orders', api_views.ZakazViewSet)
router.register(r'order-items', api_views.ZakazItemViewSet)

urlpatterns = [
    # Home
    path('', views.home, name='home'),
    
    # Registration
    path('register/', views.RegisterView.as_view(), name='register'),
    
    # API URLs
    path('api/', include(router.urls)),
    
    # Product (Tovar) URLs
    path('products/', views.TovarListView.as_view(), name='tovar_list'),
    path('products/<int:pk>/', views.TovarDetailView.as_view(), name='tovar_detail'),
    path('products/create/', views.TovarCreateView.as_view(), name='tovar_create'),
    path('products/<int:pk>/update/', views.TovarUpdateView.as_view(), name='tovar_update'),
    path('products/<int:pk>/delete/', views.TovarDeleteView.as_view(), name='tovar_delete'),
    
    # Customer (Pokupatel) URLs
    path('customers/', views.PokupatelListView.as_view(), name='pokupatel_list'),
    path('customers/<int:pk>/', views.PokupatelDetailView.as_view(), name='pokupatel_detail'),
    path('customers/create/', views.PokupatelCreateView.as_view(), name='pokupatel_create'),
    path('customers/<int:pk>/update/', views.PokupatelUpdateView.as_view(), name='pokupatel_update'),
    path('customers/<int:pk>/delete/', views.PokupatelDeleteView.as_view(), name='pokupatel_delete'),
    
    # Order (Zakaz) URLs
    path('orders/', views.ZakazListView.as_view(), name='zakaz_list'),
    path('orders/<int:pk>/', views.ZakazDetailView.as_view(), name='zakaz_detail'),
    path('orders/create/', views.ZakazCreateView.as_view(), name='zakaz_create'),
    path('orders/<int:pk>/update/', views.ZakazUpdateView.as_view(), name='zakaz_update'),
    path('orders/<int:pk>/delete/', views.ZakazDeleteView.as_view(), name='zakaz_delete'),
    path('orders/<int:pk>/cancel/', views.cancel_order, name='zakaz_cancel'),
    
    # Place order from product
    path('products/<int:pk>/order/', views.place_order, name='place_order'),
]

