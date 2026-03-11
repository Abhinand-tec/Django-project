from django.urls import path
from . import views

urlpatterns = [
    path('api/products/', views.product_api),
    path('api/products/create/', views.product_create),
    path('api/products/delete/<int:id>/', views.product_delete,name='product_delete'),
    path('api/products/<int:pk>/',views.product_detail,name='product_detail'),

    path('products/',views.product_list),
]

