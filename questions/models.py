from django.db import models


class Product(models.Model):
    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'

    product_name = models.CharField()
    product_price = models.FloatField()

    def __str__(self):
        return self.product_name


class Company(models.Model):
    company_name = models.CharField(null=True)

    # product_name = models.ManyToManyField(
    #     Product, null=True
    # )
    # product_price = models.ManyToManyField(
    #         Product, null=True
    # )


    products = models.ManyToManyField(
            Product, default=None
    )
    release_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.company_name
