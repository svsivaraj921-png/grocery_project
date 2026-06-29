from django.db import models


class Category(models.Model):

    name = models.CharField(
        max_length=100
    )

    def __str__(self):

        return self.name


class Product(models.Model):

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        null=True
    )

    name = models.CharField(
        max_length=100
    )

    buy_price = models.IntegerField()

    sell_price = models.IntegerField()

    quantity = models.IntegerField()

    def __str__(self):

        return self.name


class Customer(models.Model):

    name = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=20
    )

    def __str__(self):

        return self.name


class Sale(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        null=True
    )

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField()

    created = models.DateTimeField(
        auto_now_add=True
    )

    def save(
        self,
        *args,
        **kwargs
    ):

        self.product.quantity -= (
            self.quantity
        )

        self.product.save()

        super().save(
            *args,
            **kwargs
        )

    def __str__(self):

        return self.product.name


class Purchase(models.Model):

    product = models.ForeignKey(
        Product,
        on_delete=models.CASCADE
    )

    quantity = models.IntegerField()

    created = models.DateTimeField(
        auto_now_add=True
    )

    def save(
        self,
        *args,
        **kwargs
    ):

        self.product.quantity += (
            self.quantity
        )

        self.product.save()

        super().save(
            *args,
            **kwargs
        )

    def __str__(self):

        return self.product.name


class Invoice(models.Model):

    customer = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE
    )

    sale = models.ForeignKey(
        Sale,
        on_delete=models.CASCADE
    )

    total = models.IntegerField(
        default=0
    )

    created = models.DateTimeField(
        auto_now_add=True
    )

    def save(
        self,
        *args,
        **kwargs
    ):

        self.total = (

            self.sale.product.sell_price

            *

            self.sale.quantity

        )

        super().save(
            *args,
            **kwargs
        )

    def __str__(self):

        return str(
            self.id
        )


class Supplier(models.Model):

    name = models.CharField(
        max_length=100
    )

    phone = models.CharField(
        max_length=20
    )

    address = models.TextField()

    def __str__(self):

        return self.name