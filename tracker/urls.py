from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                       # Homepage
    path('items/', views.view_items, name='view_items'),    # View all tracked items
    path('add-item/', views.add_item, name='add_item'),     # Form to add item (optionally with barcode)
    path('scan/', views.scan_product, name='scan'), # Barcode scanner page
    path('products/', views.product_list, name='product_list'),  # JSON API list of products
    path('lookup-product/', views.lookup_product, name='lookup_product'),
    path('delete-item/<int:item_id>/', views.delete_item, name='delete_item'),
    path('ocr-expiry/', views.ocr_expiry_view, name='ocr_expiry'),
]

