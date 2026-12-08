from django.contrib import admin

# Register your models here.
from . import models


@admin.register(models.Company)
class CompanyAdmin(admin.ModelAdmin):
    pass
