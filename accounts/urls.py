from django.urls import path
from . import views


urlpatterns = [

path(
'',
views.home
),

path(
'products/',
views.products
),

path(
'delete/<int:id>',
views.delete
),

path(
'edit/<int:id>',
views.edit
),

path(
'reports/',
views.reports
),

path(
'invoices/',
views.invoices
),

]