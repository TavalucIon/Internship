from django.contrib import admin

from apps.blog.models import Blog, Category, Comment


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "enabled", "posted")
    list_filter = ("enabled", "category")
    search_fields = ("title", "body")


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "slug")
    search_fields = ("title",)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("id", "blog", "text", "posted")
    list_filter = ("blog",)
    search_fields = ("text",)
