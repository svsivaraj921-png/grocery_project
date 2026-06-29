from django.shortcuts import render, redirect
from .models import *


def home(request):

    total_product = Product.objects.count()

    total_category = Category.objects.count()

    total_stock = sum(
        Product.objects.values_list(
            'quantity',
            flat=True
        )
    )

    low_stock = Product.objects.filter(
        quantity__lt=10
    ).count()

    profit = 0

    for i in Product.objects.all():

        profit += (

            i.sell_price

            -

            i.buy_price

        ) * (

            i.quantity

        )

    return render(
        request,
        'home.html',
        {
            'product': total_product,

            'category': total_category,

            'stock': total_stock,

            'low_stock': low_stock,

            'profit': profit
        }
    )


def products(request):

    if request.method == "POST":

        category = Category.objects.get(
            id=request.POST['category']
        )

        Product.objects.create(

            category=category,

            name=request.POST['name'],

            buy_price=request.POST[
                'buy_price'
            ],

            sell_price=request.POST[
                'sell_price'
            ],

            quantity=request.POST[
                'quantity'
            ]

        )

        return redirect(
            '/products/'
        )

    search = request.GET.get(
        'search'
    )

    if search:

        data = Product.objects.filter(
            name__icontains=search
        )

    else:

        data = Product.objects.all()

    return render(
        request,
        'products.html',
        {
            'products': data,

            'category':
            Category.objects.all()
        }
    )


def delete(
    request,
    id
):

    Product.objects.get(
        id=id
    ).delete()

    return redirect(
        '/products/'
    )


def edit(
    request,
    id
):

    item = Product.objects.get(
        id=id
    )

    if request.method == "POST":

        item.name = request.POST[
            'name'
        ]

        item.buy_price = request.POST[
            'buy_price'
        ]

        item.sell_price = request.POST[
            'sell_price'
        ]

        item.quantity = request.POST[
            'quantity'
        ]

        item.save()

        return redirect(
            '/products/'
        )

    return render(
        request,
        'edit.html',
        {
            'item': item,

            'category':
            Category.objects.all()
        }
    )


def reports(request):

    data = Sale.objects.all()

    return render(
        request,
        'reports.html',
        {
            'sales': data
        }
    )


def invoices(request):

    data = Invoice.objects.all()

    return render(
        request,
        'invoices.html',
        {
            'invoice': data
        }
    )