from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin,BaseUserManager
from .managers import CustomUserManager


class CustomUser(AbstractBaseUser,PermissionsMixin):
    class Role(models.TextChoices):
        BYUER = "byuer", "Byuer"
        SELLER = "seller", "Seller"
    class Status(models.TextChoices):
        ACTIVE = "active", "Active"
        INACTIVE = "inactive", "Inactive"

    email = models.EmailField(unique=True)
    name = models.CharField(max_length=500, blank=True)

    role = models.CharField(choices=Role.choices, max_length=20, default=Role.BYUER)
    status = models.CharField(choices=Status.choices, max_length=20, default=Status.ACTIVE)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    objects = CustomUserManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS =[]




