from .models import Product, Category, SupCategory, Review
from modeltranslation.translator import TranslationOptions,register

@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('product_name', 'descriptions')


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)



@register(SupCategory)
class SupCategoryTranslationOptions(TranslationOptions):
    fields = ('subcategory_name',)


@register(Review)
class ReviewTranslationOptions(TranslationOptions):
    fields = ('comment',)