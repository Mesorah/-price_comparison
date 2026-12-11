from django.contrib import admin

from . import models


@admin.register(models.SessionQuestion)
class SessionQuestionAdmin(admin.ModelAdmin):
    pass


@admin.register(models.PurchasedProduct)
class PurchasedProductAdmin(admin.ModelAdmin):
    pass
