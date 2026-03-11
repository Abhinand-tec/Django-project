from django.shortcuts import render, redirect, get_object_or_404
from .models import Product
from .forms import ProductForm, SignupForm

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import mixins, generics

from .serializers import ProductSerializer


# ------------------ APIView FUNCTIONS ------------------

# GET all products
@api_view(['GET'])
def product_api(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


# POST create product
@api_view(['POST'])
def product_create(request):

    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors)


# DELETE product
@api_view(['DELETE'])
def product_delete(request, id):

    try:
        product = Product.objects.get(id=id)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"})

    product.delete()

    return Response({"message": "Product deleted successfully"})


# GET single product
@api_view(['GET'])
def product_detail(request, pk):

    try:
        product = Product.objects.get(id=pk)
    except Product.DoesNotExist:
        return Response({"error": "Product not found"})

    serializer = ProductSerializer(product)
    return Response(serializer.data)


# ------------------ GENERIC API VIEW (Mixins) ------------------

class ProductListCreate(
        mixins.ListModelMixin,
        mixins.CreateModelMixin,
        generics.GenericAPIView):

    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    # GET - list products
    def get(self, request):
        return self.list(request)

    # POST - create product
    def post(self, request):
        return self.create(request)


from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer
from .filters import ProductFilter


@api_view(['GET'])
def product_list(request):

    queryset = Product.objects.all()

    # Filtering using django-filter
    product_filter = ProductFilter(request.GET, queryset=queryset)
    queryset = product_filter.qs

    # Search
    search = request.GET.get('search')
    if search:
        queryset = queryset.filter(name__icontains=search)

    # Ordering
    ordering = request.GET.get('ordering')
    if ordering:
        queryset = queryset.order_by(ordering)

    serializer = ProductSerializer(queryset, many=True)
    return Response(serializer.data) 