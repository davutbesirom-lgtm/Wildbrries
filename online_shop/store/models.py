from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models.fields import return_None
from django.template.defaultfilters import first
from django.template.defaulttags import comment
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(15),
                                                      MaxValueValidator(70)], null=True, default=True)

    phone_number = PhoneNumberField()
    STATUS_CHOICES = (
        ('gold', 'gold'), #75%
        ('sliver', 'sliver'), #50%
        ('bronze','bronze'), #25%
        ('simple','simple') #0%

    )
    status = models.CharField(max_length=32, choices=STATUS_CHOICES, default='simple')
    data_created = models.DateField(auto_now_add=True)


    def __str__(self):
        return f'{self.first_name}-{self.last_name}'


class Category(models.Model):
     category_image = models.ImageField(upload_to='category/')
     category_name = models.CharField(max_length=64, unique=True)

     def __str__(self):
        return self.category_name


class SupCategory(models.Model):
     category=models.ForeignKey(Category, on_delete=models.CASCADE,related_name='subcategory')
     subcategory_name = models.CharField(max_length=64, unique=True)

     def __str__(self):
        return self.subcategory_name


class Product(models.Model):
     product_name =models.CharField(max_length=64)
     price = models.PositiveSmallIntegerField()
     subcategory = models.ForeignKey(SupCategory, on_delete=models.CASCADE,related_name='sub_category_product')
     article_number = models.PositiveSmallIntegerField(unique=True)
     descriptions = models. TextField()
     video = models.FileField(upload_to='product_video/',null=True, blank=True)

     def __str__(self):
        return self.product_name

     def get_avg_rating(self):
         rating = self.review_product.all()
         if rating.exists():
            return sum([i.stars for i in rating]) / rating.count()
         return 0

     def count_person(self):
         rating = self.review_product.all()
         return rating.count()


class ProductImage(models.Model):
     product_image = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='image_product')
     image = models.ImageField(upload_to='product_image/')


class Review(models.Model):
     user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
     product = models.ForeignKey(Product, on_delete=models.CASCADE,related_name='review_product')
     comment = models.TextField(null=True, blank=True)
     stars = models.PositiveSmallIntegerField(choices=[(i,str(i))for i in range(1,6)],null=True, blank=True)
     created_date = models.DateField(auto_now_add=True)

     def __str__(self):
         return f'{self.stars}'

class Cart(models.Model):
     user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

     def __str__(self):
         return f'{self.user}'


     def get_total_price(self):
         return sum([i.get_total_price() for i in self.items.all()])

class CartItems(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    quantity = models.PositiveSmallIntegerField(default=1)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)


    def __str__(self):
        return f'{self.cart} - {self.product} , {self.quantity}шт'


    def get_total_price(self):
        return self.quantity * self.product.price



