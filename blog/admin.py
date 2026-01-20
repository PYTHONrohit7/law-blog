from django.contrib import admin
from django.utils.html import format_html
from .models import Category, Tag, Post, Comment, PostLike

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'colored_icon')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)
    
    def colored_icon(self, obj):
        return format_html(
            '<span style="color: {};">●</span> {}',
            obj.color,
            obj.icon
        )
    colored_icon.short_description = 'Color & Icon'


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'status_badge', 'is_featured', 'views_count', 'published_at')
    list_filter = ('status', 'category', 'is_featured', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ('title', 'author__username', 'content')
    readonly_fields = ('views_count', 'likes_count', 'created_at', 'updated_at', 'published_at')
    filter_horizontal = ('tags',)
    
    fieldsets = (
        ('Article Info', {
            'fields': ('title', 'slug', 'author', 'category', 'tags', 'status')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'featured_image')
        }),
        ('SEO', {
            'fields': ('seo_title', 'seo_description'),
            'classes': ('collapse',)
        }),
        ('Admin Options', {
            'fields': ('is_featured', 'rejection_reason')
        }),
        ('Statistics', {
            'fields': ('views_count', 'likes_count', 'created_at', 'updated_at', 'published_at'),
            'classes': ('collapse',)
        }),
    )

    def status_badge(self, obj):
        colors = {
            'draft': '#gray',
            'submitted': '#yellow',
            'published': '#green',
            'rejected': '#red'
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            colors.get(obj.status, '#gray'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'

    def save_model(self, request, obj, form, change):
        if not change:
            obj.author = request.user
        super().save_model(request, obj, form, change)


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author_name', 'post', 'is_approved', 'created_at')
    list_filter = ('is_approved', 'created_at')
    search_fields = ('author_name', 'author_email', 'post__title', 'content')
    readonly_fields = ('created_at', 'updated_at')
    actions = ['approve_comments', 'reject_comments']

    def approve_comments(self, request, queryset):
        queryset.update(is_approved=True)
    approve_comments.short_description = "Approve selected comments"

    def reject_comments(self, request, queryset):
        queryset.update(is_approved=False)
    reject_comments.short_description = "Reject selected comments"


@admin.register(PostLike)
class PostLikeAdmin(admin.ModelAdmin):
    list_display = ('post', 'user_ip', 'created_at')
    list_filter = ('created_at', 'post')
    search_fields = ('post__title', 'user_ip')
    readonly_fields = ('created_at',)
