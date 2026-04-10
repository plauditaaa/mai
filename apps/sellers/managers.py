from django.db import models

class SellerRequestManager(models.Manager):
    def can_create_request(self,user):
        total_requests = self.filter(user=user).count()
        if total_requests >= 10:
            return False
        has_pending=self.filter(user=user,status="pending").exists()
        if has_pending:
            return False
        return True, None
    def create_request(self,user,store_name,reason,example_products=""):
        can_create, error = self.can_create_request(user)
        if not can_create:
            raise ValueError(error)
        return self.create(user=user,store_name=store_name,reason=reason,example_products=example_products)