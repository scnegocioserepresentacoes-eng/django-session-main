from django.urls import path
from . import views

urlpatterns = [
    # path('set/', views.set_session, name='set_session'),
    # path('get/', views.get_session, name='get_session'),
    # path('del/', views.delete_key, name='delete_key'),
    # path('flush/', views.flush_session, name='flush_session'),
    # path('expiry/', views.set_custom_expiry, name='set_expiry'),
    path('add/<int:product_id>/', views.add_to_cart, name='add_to_cart'),
    path('show/', views.show_cart, name='show_cart'),
    path('remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
]
