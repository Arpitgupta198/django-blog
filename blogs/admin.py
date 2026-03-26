from django.contrib import admin
from .models import Category, Blog

class BlogAdmin(admin.ModelAdmin):
    
    prepopulated_fields = {"slug": ("title",)}
    list_display = ("title", "category", "status", "created_at")
    search_fields = ("title", "category__category_name", "status")
admin.site.register(Category)
admin.site.register(Blog, BlogAdmin)