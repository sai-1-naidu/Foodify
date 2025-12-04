from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView as AuthLoginView
from django.urls import reverse_lazy
from Base_App.models import BookTable, AboutUs, Feedback, ItemList, Items

def add_to_cart(request):
    item_id = request.POST.get("item_id")
    item = get_object_or_404(Items, id=item_id)

    cart = request.session.get("cart", {})

    if item_id in cart:
        cart[item_id]["quantity"] += 1
    else:
        cart[item_id] = {"name": item.Item_name, "price": item.Price, "quantity": 1}

    request.session["cart"] = cart
    return JsonResponse({"message": "Item added", "cart": cart})


def update_cart(request):
    item_id = request.POST.get("item_id")
    action = request.POST.get("action")

    cart = request.session.get("cart", {})

    if item_id in cart:
        if action == "increase":
            cart[item_id]["quantity"] += 1
        elif action == "decrease":
            cart[item_id]["quantity"] -= 1
            if cart[item_id]["quantity"] <= 0:
                del cart[item_id]

    request.session["cart"] = cart
    return JsonResponse({"cart": cart})


def remove_item(request):
    item_id = request.POST.get("item_id")

    cart = request.session.get("cart", {})
    if item_id in cart:
        del cart[item_id]

    request.session["cart"] = cart
    return JsonResponse({"cart": cart})


def get_cart_items(request):
    cart = request.session.get("cart", {})
    items = []
    total = 0

    for item_id, item in cart.items():
        amount = item["price"] * item["quantity"]
        total += amount
        items.append({
            "id": item_id,
            "name": item["name"],
            "quantity": item["quantity"],
            "price": item["price"],
            "total": amount,
        })

    return JsonResponse({"items": items, "total": total})


class LoginView(AuthLoginView):
    template_name = 'login.html'
    def get_success_url(self):
        if self.request.user.is_staff:
            return reverse_lazy('admin:index')
        return reverse_lazy('Home')


def LogoutView(request):
    logout(request)
    return redirect("Home")


def SignupView(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect("Home")
    return render(request, "login.html", {"form": form, "tab": "signup"})


def HomeView(request):
    return render(request, "home.html", {
        "items": Items.objects.all(),
        "list": ItemList.objects.all(),
        "review": Feedback.objects.filter(Rating__gte=1).order_by("-id")[:6],
    })



def AboutView(request):
    return render(request, "about.html", {"data": AboutUs.objects.all()})


def MenuView(request):
    return render(request, "menu.html", {
        "items": Items.objects.all(),
        "list": ItemList.objects.all()
    })


def FeedbackView(request):
    if request.method == "POST":
        Feedback(
            User_name=request.POST.get("User_name"),
            Description=request.POST.get("Description"),
            Rating=request.POST.get("Rating"),
            Image=request.FILES.get("Selfie")
        ).save()
        messages.success(request, "Thank you for your feedback!")
    return render(request, "feedback.html")


def BookTableView(request):
    return render(request, "book_table.html", {
        "google_maps_api_key": settings.GOOGLE_MAPS_API_KEY
    })
def clear_cart(request):
    if request.method == 'POST' and request.user.is_authenticated:
        request.session['cart'] = {}
        return JsonResponse({'message': 'Cart cleared', 'cart': {}})
    return JsonResponse({'error': 'Invalid request'}, status=400)
def remove_from_cart(request):
    if request.method == 'POST' and request.user.is_authenticated:
        item_id = request.POST.get('item_id')

        cart = request.session.get('cart', {})

        if item_id in cart:
            del cart[item_id]  # Remove the item fully

        request.session['cart'] = cart

        updated_items = [
            {
                'id': key,
                'name': val['name'],
                'quantity': val['quantity'],
                'price': val['price'],
                'total': val['quantity'] * val['price']
            }
            for key, val in cart.items()
        ]

        return JsonResponse({'items': updated_items})

    return JsonResponse({'error': 'Invalid request'}, status=400)

def update_cart(request):
    if request.method == 'POST' and request.user.is_authenticated:
        item_id = request.POST.get('item_id')
        action = request.POST.get('action')

        cart = request.session.get('cart', {})

        if item_id in cart:
            if action == 'increase':
                cart[item_id]['quantity'] += 1
            elif action == 'decrease':
                cart[item_id]['quantity'] -= 1

                # remove item if quantity becomes zero
                if cart[item_id]['quantity'] <= 0:
                    del cart[item_id]

        request.session['cart'] = cart

        # Return updated cart data
        updated_items = [
            {
                'id': key,
                'name': val['name'],
                'quantity': val['quantity'],
                'price': val['price'],
                'total': val['quantity'] * val['price']
            }
            for key, val in cart.items()
        ]
        return JsonResponse({'items': updated_items})

    return JsonResponse({'error': 'Invalid request'}, status=400)
