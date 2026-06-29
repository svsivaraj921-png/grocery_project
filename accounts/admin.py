from django.contrib import admin
from .models import *


admin.site.register(
    Category
)

admin.site.register(
    Product
)

admin.site.register(
    Customer
)

admin.site.register(
    Sale
)

admin.site.register(
    Purchase
)

admin.site.register(
    Invoice
)
admin.site.register(
Supplier
)