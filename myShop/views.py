from django.shortcuts import render, get_object_or_404
from . import models


def category_list(request):
    categories = models.Category.objects.all()

    return render(request, 'categories.html', {
        'categories': categories
    })


def product_list(request):
    products = models.Product.objects.all().order_by('-price')

    return render(request, 'products.html', {
        'products': products
    })


def category_products(request, category_id):
    category = get_object_or_404(models.Category, id=category_id)

    products = models.Product.objects.filter(category=category)

    return render(request, 'category_products.html', {
        'category': category,
        'products': products
    })