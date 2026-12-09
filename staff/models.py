from django.db import models

from questions.models import Product


class SessionQuestion(models.Model):
    name = models.CharField()
    products = models.ManyToManyField(
        Product, related_name='session_products'
    )

    def __str__(self):
        return self.name
