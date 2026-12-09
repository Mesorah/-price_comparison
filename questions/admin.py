from django.contrib import admin

from . import models


@admin.register(models.Company)
class CompanyAdmin(admin.ModelAdmin):
    pass


@admin.register(models.Product)
class Productdmin(admin.ModelAdmin):
    pass


@admin.register(models.Companyproduct)
class CompanyproductAdmin(admin.ModelAdmin):
    pass
