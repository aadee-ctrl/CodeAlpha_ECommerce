from django.shortcuts import render
from django.http import JsonResponse
import json
from .models import Product, Order, OrderItem

def store(request):
    products = Product.objects.all() 
    context = {'products': products}
    return render(request, 'store/store.html', context)

def cart(request):
    # Check if the user is logged in
    if request.user.is_authenticated:
        # Find their open order
        order, created = Order.objects.get_or_create(user=request.user, complete=False)
        # Grab all the items attached to that specific order
        items = order.orderitem_set.all()
    else:
        # If they aren't logged in, return an empty cart for now
        items = []
        order = {'get_cart_total': 0, 'get_cart_items': 0}

    context = {'items': items, 'order': order}
    return render(request, 'store/cart.html', context)

def updateItem(request):
    data = json.loads(request.body)
    productId = data['productId']
    action = data['action']

    print('Action:', action)
    print('Product:', productId)

    # 1. Identify the user and the product
    user = request.user
    product = Product.objects.get(id=productId)

    # 2. Find their open cart (or create a new one if it doesn't exist)
    order, created = Order.objects.get_or_create(user=user, complete=False)

    # 3. Check if this specific item is already in the cart
    orderItem, created = OrderItem.objects.get_or_create(order=order, product=product)

    # 4. Update the quantity
    if action == 'add':
        orderItem.quantity = (orderItem.quantity + 1)
    elif action == 'remove':
        orderItem.quantity = (orderItem.quantity - 1)

    orderItem.save()

    # 5. Remove the item completely if quantity drops to zero
    if orderItem.quantity <= 0:
        orderItem.delete()

    return JsonResponse('Item was added successfully', safe=False)