
from django.contrib.auth.decorators import login_required

 
@login_required
def order_history(request):
    orders = request.user.orders.all().order_by('-created_at')
    return render(request, 'shop/order_history.html', {'orders': orders})

 
@login_required
def order_update(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    if request.method == 'POST':
        order.address = request.POST.get('address', order.address)
        order.phone = request.POST.get('phone', order.phone)
        order.payment_method = request.POST.get('payment_method', order.payment_method)
        order.save()
        return redirect('shop:order_history')
    return render(request, 'shop/order_update.html', {'order': order})

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Product, UserProfile, Order
from .forms import UserProfileForm
from .forms_product import ProductForm
from django.contrib.admin.views.decorators import staff_member_required

@staff_member_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('shop:product_list')
    else:
        form = ProductForm()
    return render(request, 'shop/product_form.html', {'form': form, 'action': 'Create'})

@staff_member_required
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            return redirect('shop:product_detail', pk=product.pk)
    else:
        form = ProductForm(instance=product)
    return render(request, 'shop/product_form.html', {'form': form, 'action': 'Update'})

@staff_member_required
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        return redirect('shop:product_list')
    return render(request, 'shop/product_confirm_delete.html', {'product': product})

@login_required
def profile_view(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    return render(request, 'shop/profile.html', {'profile': profile})

@login_required
def profile_edit(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('shop:profile')
    else:
        form = UserProfileForm(instance=profile)
    return render(request, 'shop/profile_edit.html', {'form': form})

@login_required
def profile_delete(request):
    if request.method == 'POST':
        user = request.user
        user.delete()
        return redirect('shop:product_list')
    return render(request, 'shop/profile_delete.html')



def _get_cart(request):
    return request.session.get("cart", {})


def _save_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


# ---------- Product Views ----------

def product_list(request):
    products = Product.objects.all()
    return render(request, "shop/product_list.html", {"products": products})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, "shop/product_detail.html", {"product": product})


# ---------- Cart Views ----------

def add_to_cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart = _get_cart(request)

    product_id_str = str(product_id)
    cart[product_id_str] = cart.get(product_id_str, 0) + 1

    _save_cart(request, cart)
    return redirect("shop:cart_detail")


def remove_from_cart(request, product_id):
    cart = _get_cart(request)
    product_id_str = str(product_id)

    if product_id_str in cart:
        del cart[product_id_str]
        _save_cart(request, cart)

    return redirect("shop:cart_detail")


def cart_detail(request):
    cart = _get_cart(request)

    cart_items = []
    total = 0

    for product_id_str, qty in cart.items():
        product = get_object_or_404(Product, pk=int(product_id_str))
        subtotal = product.price * qty
        total += subtotal
        cart_items.append({
            "product": product,
            "quantity": qty,
            "subtotal": subtotal,
        })

    context = {
        "cart_items": cart_items,
        "total": total,
    }
    return render(request, "shop/cart.html", context)
 


# ---------- Checkout Views ----------

def checkout(request):
    cart = _get_cart(request)

    if not cart:
        # no items, send back to product list
        return redirect("shop:product_list")

    if request.method == "POST":
        # Simulate payment and save order
        from .models import Order, OrderItem
        full_name = request.POST.get('full_name', request.user.get_full_name() or request.user.username)
        email = request.POST.get('email', request.user.email)
        phone = request.POST.get('phone', '')
        address = request.POST.get('address', '')
        payment_method = request.POST.get('payment_method', 'cod')
        order = Order.objects.create(
            user=request.user if request.user.is_authenticated else None,
            full_name=full_name,
            email=email,
            phone=phone,
            address=address,
            payment_method=payment_method,
            is_paid=True
        )
        # Create OrderItems for each cart item
        for product_id_str, qty in cart.items():
            product = get_object_or_404(Product, pk=int(product_id_str))
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=qty,
                price=product.price
            )
        request.session["cart"] = {}
        return redirect("shop:checkout_success")

    # show summary page
    cart_items = []
    total = 0
    for product_id_str, qty in cart.items():
        product = get_object_or_404(Product, pk=int(product_id_str))
        subtotal = product.price * qty
        total += subtotal
        cart_items.append(
            {
                "product": product,
                "quantity": qty,
                "subtotal": subtotal,
            }
        )
    return render(
        request,
        "shop/checkout.html",
        {
            "cart_items": cart_items,
            "total": total,
            "user": request.user,
        },
    )


def checkout_success(request):
    return render(request, "shop/checkout_success.html")