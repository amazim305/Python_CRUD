from django.shortcuts import render, redirect, get_object_or_404
from .forms import ProductForm
from .models import Product  # ✅ Capitalized

# Home view
def home_view(request):
    return render(request, 'invapp/home.html')


# Create product
def product_create_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'invapp/product_form.html', {'form': form})


# List products
def product_list_view(request):
    products = Product.objects.all()
    return render(request, 'invapp/product_list.html', {'products': products})


# Update product
def product_update_view(request, product_id):
    product = get_object_or_404(Product, product_id=product_id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)

    return render(request, 'invapp/product_form.html', {'form': form})


# Delete product
def product_delete_view(request, product_id):
    product = get_object_or_404(Product, product_id=product_id)

    if request.method == 'POST':
        product.delete()
        return redirect('product_list')

    return render(request, 'invapp/product_confirm_delete.html', {'product': product})
