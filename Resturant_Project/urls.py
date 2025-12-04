from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from Base_App.views import *

from Base_App.views import (
    HomeView, AboutView, MenuView, BookTableView, FeedbackView,
    LoginView, SignupView, LogoutView,
    add_to_cart, remove_from_cart, get_cart_items,
    update_cart, clear_cart
)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView, name='Home'),
    path('about/', AboutView, name='About'),
    path('menu/', MenuView, name='Menu'),
    path('book_table/', BookTableView, name='Book_Table'),
    path('feedback/', FeedbackView, name='Feedback_Form'),
    path('login/', LoginView.as_view(), name='login'),
    path('signup/', SignupView, name='signup'),
    path('logout/', LogoutView, name='logout'),

    # Cart functionality
    path('add-to-cart/', add_to_cart, name='add_to_cart'),
    path('update-cart/', update_cart, name='update_cart'),
    path('remove-from-cart/', remove_from_cart, name='remove_from_cart'),
    path('clear-cart/', clear_cart, name='clear_cart'),
    path('get-cart-items/', get_cart_items, name='get_cart_items'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
