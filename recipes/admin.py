from django.contrib import admin
from .models import Category, Recipe

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'servings', 'prep_time_minutes', 'created_on')
    list_filter = ('category',)
    search_fields = ('title', 'ingredients')
    prepopulated_fields = {'slug': ('title',)}