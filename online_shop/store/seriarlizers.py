from rest_framework import serializers
from .models import (UserProfile, Category, SupCategory, Product,
                   ProductImage, Review, Cart, CartItems)


from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password', 'first_name', 'last_name',
                  'age', 'phone_number', 'status', )
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileSimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class CategoryListSerializer(serializers .ModelSerializer):
    class Meta:
        model = Category
        fields =['id', 'category_image', 'category_name']


class SubCategoryListSerializer(serializers .ModelSerializer):
    class Meta:
        model = SupCategory
        fields =['subcategory_name']


class CategoryDetailSerializer(serializers .ModelSerializer):
    subcategory = SubCategoryListSerializer(many=True, read_only=True)
    class Meta:
        model = Category
        fields =['category_name','subcategory']

class ProductImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductImage
        fields = ['product_image']

class SubCategorySimpleSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupCategory
        fields =['subcategory_name']


class ProductListSerializer(serializers.ModelSerializer):
    image_product = ProductImageSerializer(many=True, read_only=True)
    subcategory = SubCategoryListSerializer()
    get_avg_rating = serializers.SerializerMethodField()
    count_person = serializers.SerializerMethodField()

    class Meta:
        model = Product
        fields =['id', 'image_product', 'price', 'product_name', 'subcategory', 'get_avg_rating', 'count_person']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating()


    def count_person(self,odj):
        return odj.count_person()


class SubCategoryDetailSerializer(serializers.ModelSerializer):
    sub_category_product = ProductListSerializer(many=True, read_only=True)
    class Meta:
        model = SupCategory
        fields =['subcategory_name', 'sub_category_product']


class ReviewSerializer(serializers.ModelSerializer):
    user = UserProfileSimpleSerializer()
    class Meta:
        model = Review
        fields =['id', 'comment', 'stars', 'user',  'created_date']


class ProductDetailSerializer(serializers.ModelSerializer):
    image_product = ProductImageSerializer(many=True, read_only=True)
    subcategory = SubCategoryListSerializer()
    review_product = ReviewSerializer(many=True, read_only=True)
    class Meta:
        model = Product
        fields =['id', 'image_product','price', 'subcategory', 'product_name'
                 'article_number', 'descriptions', 'video', 'review_product']


class SubCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SupCategory
        fields =['id', 'subcategory_name']


# class CartSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Cart
#         fields ='__all__'


class CartItemsSerializer(serializers.ModelSerializer):
    product = ProductListSerializer(read_only=True)
    product_id = serializers.PrimaryKeyRelatedField(queryset=Product.objects.all(),
                                                    write_only=True,
                                                    source='product')
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = CartItems
        fields = ['id','product', 'product_id', 'quantity', 'total_price']


    def get_total_price(self, obj):
        return obj.get_total_price()


class CartSerializer(serializers.ModelSerializer):
    items = CartItemsSerializer(many=True, read_only=True)
    total_price = serializers.SerializerMethodField()

    class Meta:
        model = Cart
        fields =['id', 'user', 'items', 'total_price']

    def get_total_price(self, obj):
        return obj.get_total_price()
