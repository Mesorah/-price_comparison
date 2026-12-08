from django.db import models

# class Company(models.Model):
#     name = models.CharField(blank=True, null=True)

#     def __str__(self):
#         return self.name

# class Product(models.Model):
#     pass



class Company(models.Model):
    company_name = models.CharField(null=True)
    # product_name = models.CharField()
    product_price = models.FloatField()
    release_date = models.DateField(auto_now=True)

    def __str__(self):
        return self.company_name
