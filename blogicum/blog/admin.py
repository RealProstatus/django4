from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import Group

from .models import Category, Comment, Location, Post, User

admin.site.empty_value_display = '-пусто-'
admin.site.unregister(User)
admin.site.unregister(Group)


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = (
        'id',
        'username',
        'email',
        'first_name',
        'last_name',
        'is_staff',
        'posts_count',
    )
    list_display_links = ('id', 'username')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active')

    @admin.display(description='Постов у пользователя')
    def posts_count(self, obj):
        return obj.posts.count()


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'author',
        'category',
        'pub_date',
        'location',
        'is_published',
        'comments_count',
        'created_at',
    )
    list_display_links = ('id', 'title')
    list_editable = ('category', 'is_published', 'location')
    search_fields = ('title', 'text')
    list_filter = ('category', 'is_published', 'location', 'created_at')

    @admin.display(description='Комментариев')
    def comments_count(self, obj):
        return obj.comments.count()


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'pk',
        'title',
        'description',
        'slug',
        'is_published',
        'created_at',
    )
    list_editable = ('slug', 'is_published')
    search_fields = ('title', 'slug')
    list_filter = ('is_published', 'created_at')


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ('pk', 'name', 'is_published', 'created_at')
    list_editable = ('is_published',)
    search_fields = ('name',)
    list_filter = ('is_published', 'created_at')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'text', 'post', 'author', 'created_at')
    list_display_links = ('id', 'text')
    search_fields = ('text',)
    list_filter = ('created_at',)
