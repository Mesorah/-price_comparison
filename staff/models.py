import uuid

from django.db import models
from django.urls import reverse

from questions.models import Companyproduct, Product


class SessionQuestion(models.Model):
    token = models.UUIDField(default=uuid.uuid4, editable=True, unique=True)
    name = models.CharField(blank=False)
    products = models.ManyToManyField(
        Product, related_name='session_products'
    )

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('questions:home', kwargs={'token': self.token})


class PurchasedProduct(models.Model):
    session = models.ForeignKey(
        SessionQuestion,
        on_delete=models.CASCADE,
        related_name='purchased_products'
    )

    company_product = models.ForeignKey(
        Companyproduct, on_delete=models.CASCADE,
        related_name='purshed_product'
    )

    def __str__(self):
        return self.session.name
