from django.db import models

# class Company(models.Model):
#     name = models.CharField(blank=True, null=True)

#     def __str__(self):
#         return self.name


class Products(models.Model):
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    company_name = models.CharField(null=True)
    product_name = models.CharField()
    product_price = models.FloatField()
    release_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.product_name
