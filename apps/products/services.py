from django.core.exceptions import PermissionDenied, ValidationError
from apps.products.models import Product
from apps.sellers.models import SellerProfile
from apps.users.models import CustomUser
class ProductService:
    @staticmethod
    def __get_seller_profile(user:CustomUser) -> SellerProfile:
        try:
            return user.seller_profile
        except SellerProfile.DoesNotExist:
            raise PermissionDenied("Профиль продовца не существует")
    @staticmethod
    def _validate_user(user:CustomUser):
        if user.role != CustomUser.Role.SELLER:
            raise PermissionDenied("Только продавцы могут создавать товар")
    @classmethod
    def create_product(cls, user:CustomUser,*,title:str,description:str = "", price=None):
        cls._validate_user(user)
        seller_profile = cls.__get_seller_profile(user)
        if not title:
            raise ValidationError("Требуется название")
        if price is None or price <=0:
            raise ValidationError("Цена должна быть больше нуля")
        product = Product.objects.create(title=title, description=description, price=price,seller_profile=seller_profile)
        return product