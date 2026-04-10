from django.db import models
from django.conf import settings

from apps.sellers.managers import SellerRequestManager


class SellerRequest(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "approved"
        REJECTED = "REJECTED", "rejected"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="seller_requests")

    store_name= models.CharField(max_length=255)
    reason = models.TextField()
    example_products = models.TextField()

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    objects = SellerRequestManager()
    def __str__(self):
        return f"{self.store_name} - {self.status}"

class SellerProfile(models.Model):
    user=models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="seller_profile")
    shop_name = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.shop_name
