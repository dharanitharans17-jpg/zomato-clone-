from django.shortcuts import render, get_object_or_404, redirect
from .models import MenuItem, Order

def home(request):
    items = MenuItem.objects.all()
    return render(request, 'index.html', {'items': items})

def order_confirm(request, item_id):
    item = get_object_or_404(MenuItem, id=item_id)
    if request.method == 'POST':
        customer_name = request.POST.get('customer_name')
        quantity = int(request.POST.get('quantity', 1))
        # Create the order
        Order.objects.create(
            customer_name=customer_name,
            item=item,
            quantity=quantity,
            total_price=item.price * quantity
        )
        return redirect('order_success')
    return render(request, 'order_confirm.html', {'item': item})

def order_success(request):
    return render(request, 'order_success.html')