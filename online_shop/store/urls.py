from django.urls import include, path
from rest_framework import routers
from .views import (UserProfileViewSet, CategoryListAPIView,
                    CategoryDetailAPIVew,
                    ProductListAPIView, ProductDetailAPIView,ReviewViewSet,
                    CartViewSet, CartItemsViewSet,  SubCategoryListAPVIew, SubCategoryDetailAPIVew, RegisterView,
                    CustomLoginView, LogoutView)


router = routers.SimpleRouter()
router.register(r'admin', UserProfileViewSet, basename='admin')
router.register(r'review', ReviewViewSet, basename='review')
router.register(r'cart', CartViewSet, basename='cart')



urlpatterns = [
    path ('', include(router.urls)),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('category/',CategoryListAPIView.as_view(), name='category-list'),
    path('category/<int:pk>/',CategoryDetailAPIVew.as_view(), name='category-detail'),
    path('sub_category/', SubCategoryListAPVIew.as_view(), name='subcategory-list'),
    path('sub_category/<int:pk>', SubCategoryDetailAPIVew.as_view(), name='subcategory-detail'),
    path('product/', ProductListAPIView.as_view(), name='product-list'),
    path('product/<int:pk>/', ProductDetailAPIView.as_view(), name='subcategory-detail'),
    path('cart_item/', CartItemsViewSet.as_view({'get': 'list', 'post': 'create'})),
    path('cart_item/<int:pk>/', CartItemsViewSet.as_view({'put': 'update', 'delete': 'destroy'})),

]

