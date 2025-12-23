from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import Group
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.views import View
from django.urls import reverse_lazy
from .models import Pokupatel, Tovar, Zakaz, ZakazItem
from .forms import PokupatelForm, TovarForm, ZakazForm, UserRegisterForm


class RegisterView(View):
    """User registration view"""
    template_name = 'registration/register.html'

    def get(self, request):
        form = UserRegisterForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Create customer profile
            Pokupatel.objects.create(
                user=user,
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                email=form.cleaned_data['email'],
                phone=form.cleaned_data['phone'],
                address=form.cleaned_data['address']
            )
            
            # Add user to Customers group
            try:
                customers_group = Group.objects.get(name='Customers')
                user.groups.add(customers_group)
            except Group.DoesNotExist:
                pass
            
            messages.success(request, 'Registration successful! Please login.')
            return redirect('login')
        return render(request, self.template_name, {'form': form})


def home(request):
    """Home page showing featured products"""
    products = Tovar.objects.filter(stock__gt=0).order_by('-created_at')[:6]
    context = {
        'products': products,
        'total_products': Tovar.objects.count(),
        'total_customers': Pokupatel.objects.count(),
        'total_orders': Zakaz.objects.count(),
    }
    return render(request, 'shop/home.html', context)


# ===================== PRODUCT (TOVAR) VIEWS =====================

class TovarListView(ListView):
    model = Tovar
    template_name = 'shop/tovar_list.html'
    context_object_name = 'products'
    paginate_by = 10


class TovarDetailView(DetailView):
    model = Tovar
    template_name = 'shop/tovar_detail.html'
    context_object_name = 'product'


class TovarCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Tovar
    form_class = TovarForm
    template_name = 'shop/tovar_form.html'
    success_url = reverse_lazy('tovar_list')
    permission_required = 'shop.add_tovar'

    def form_valid(self, form):
        messages.success(self.request, 'Product created successfully!')
        return super().form_valid(form)


class TovarUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Tovar
    form_class = TovarForm
    template_name = 'shop/tovar_form.html'
    success_url = reverse_lazy('tovar_list')
    permission_required = 'shop.change_tovar'

    def form_valid(self, form):
        messages.success(self.request, 'Product updated successfully!')
        return super().form_valid(form)


class TovarDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Tovar
    template_name = 'shop/tovar_confirm_delete.html'
    success_url = reverse_lazy('tovar_list')
    permission_required = 'shop.delete_tovar'

    def form_valid(self, form):
        messages.success(self.request, 'Product deleted successfully!')
        return super().form_valid(form)


# ===================== CUSTOMER (POKUPATEL) VIEWS =====================

class PokupatelListView(LoginRequiredMixin, PermissionRequiredMixin, ListView):
    model = Pokupatel
    template_name = 'shop/pokupatel_list.html'
    context_object_name = 'customers'
    paginate_by = 10
    permission_required = 'shop.view_pokupatel'


class PokupatelDetailView(LoginRequiredMixin, DetailView):
    model = Pokupatel
    template_name = 'shop/pokupatel_detail.html'
    context_object_name = 'customer'


class PokupatelCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Pokupatel
    form_class = PokupatelForm
    template_name = 'shop/pokupatel_form.html'
    success_url = reverse_lazy('pokupatel_list')
    permission_required = 'shop.add_pokupatel'

    def form_valid(self, form):
        messages.success(self.request, 'Customer created successfully!')
        return super().form_valid(form)


class PokupatelUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Pokupatel
    form_class = PokupatelForm
    template_name = 'shop/pokupatel_form.html'
    success_url = reverse_lazy('pokupatel_list')
    permission_required = 'shop.change_pokupatel'

    def form_valid(self, form):
        messages.success(self.request, 'Customer updated successfully!')
        return super().form_valid(form)


class PokupatelDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Pokupatel
    template_name = 'shop/pokupatel_confirm_delete.html'
    success_url = reverse_lazy('pokupatel_list')
    permission_required = 'shop.delete_pokupatel'

    def form_valid(self, form):
        messages.success(self.request, 'Customer deleted successfully!')
        return super().form_valid(form)


# ===================== ORDER (ZAKAZ) VIEWS =====================

class ZakazListView(LoginRequiredMixin, ListView):
    model = Zakaz
    template_name = 'shop/zakaz_list.html'
    context_object_name = 'orders'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        # Staff/Manager can see all orders
        if user.is_staff or user.has_perm('shop.view_zakaz'):
            return Zakaz.objects.all().order_by('-created_at')
        # Regular users see only their orders
        try:
            customer = Pokupatel.objects.get(user=user)
            return Zakaz.objects.filter(customer=customer).order_by('-created_at')
        except Pokupatel.DoesNotExist:
            return Zakaz.objects.none()

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['can_delete_all'] = self.request.user.is_staff or self.request.user.has_perm('shop.delete_zakaz')
        return context


class ZakazDetailView(LoginRequiredMixin, DetailView):
    model = Zakaz
    template_name = 'shop/zakaz_detail.html'
    context_object_name = 'order'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        user = self.request.user
        order = self.get_object()
        # Check if user owns this order
        try:
            customer = Pokupatel.objects.get(user=user)
            context['is_owner'] = order.customer == customer
        except Pokupatel.DoesNotExist:
            context['is_owner'] = False
        context['can_delete'] = user.is_staff or user.has_perm('shop.delete_zakaz')
        return context


@login_required
def place_order(request, pk):
    """Place an order for a product"""
    product = get_object_or_404(Tovar, pk=pk)
    
    # Check if product is in stock
    if product.stock <= 0:
        messages.error(request, 'Sorry, this product is out of stock.')
        return redirect('tovar_detail', pk=pk)
    
    # Get or create customer profile
    try:
        customer = Pokupatel.objects.get(user=request.user)
    except Pokupatel.DoesNotExist:
        messages.error(request, 'Please complete your profile first.')
        return redirect('tovar_detail', pk=pk)
    
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > product.stock:
            messages.error(request, f'Only {product.stock} items available.')
            return redirect('tovar_detail', pk=pk)
        
        # Create order
        order = Zakaz.objects.create(
            customer=customer,
            status='pending',
            total_amount=product.price * quantity,
            shipping_address=customer.address
        )
        
        # Create order item
        ZakazItem.objects.create(
            order=order,
            product=product,
            quantity=quantity,
            price=product.price
        )
        
        # Reduce stock
        product.stock -= quantity
        product.save()
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('zakaz_detail', pk=order.pk)
    
    return render(request, 'shop/place_order.html', {'product': product})


@login_required
def cancel_order(request, pk):
    """Cancel an order - only owner can cancel their own pending orders"""
    order = get_object_or_404(Zakaz, pk=pk)
    user = request.user
    
    # Check permission
    try:
        customer = Pokupatel.objects.get(user=user)
        is_owner = order.customer == customer
    except Pokupatel.DoesNotExist:
        is_owner = False
    
    if not is_owner:
        messages.error(request, 'You can only cancel your own orders.')
        return redirect('zakaz_list')
    
    if order.status != 'pending':
        messages.error(request, 'Only pending orders can be cancelled.')
        return redirect('zakaz_detail', pk=pk)
    
    if request.method == 'POST':
        # Restore stock
        for item in order.items.all():
            item.product.stock += item.quantity
            item.product.save()
        
        order.status = 'cancelled'
        order.save()
        messages.success(request, f'Order #{order.id} has been cancelled.')
        return redirect('zakaz_list')
    
    return render(request, 'shop/zakaz_cancel.html', {'order': order})


class ZakazCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Zakaz
    form_class = ZakazForm
    template_name = 'shop/zakaz_form.html'
    success_url = reverse_lazy('zakaz_list')
    permission_required = 'shop.add_zakaz'

    def form_valid(self, form):
        messages.success(self.request, 'Order created successfully!')
        return super().form_valid(form)


class ZakazUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Zakaz
    form_class = ZakazForm
    template_name = 'shop/zakaz_form.html'
    success_url = reverse_lazy('zakaz_list')
    permission_required = 'shop.change_zakaz'

    def form_valid(self, form):
        messages.success(self.request, 'Order updated successfully!')
        return super().form_valid(form)


class ZakazDeleteView(LoginRequiredMixin, DeleteView):
    model = Zakaz
    template_name = 'shop/zakaz_confirm_delete.html'
    success_url = reverse_lazy('zakaz_list')

    def dispatch(self, request, *args, **kwargs):
        # Only staff/manager can delete orders
        if not (request.user.is_staff or request.user.has_perm('shop.delete_zakaz')):
            messages.error(request, 'You do not have permission to delete orders.')
            return redirect('zakaz_list')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        messages.success(self.request, 'Order deleted successfully!')
        return super().form_valid(form)
