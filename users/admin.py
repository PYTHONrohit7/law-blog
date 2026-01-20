from django.contrib import admin
from django.utils.html import format_html
from .models import UserProfile, AuthorUpgradeRequest

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'role_badge', 'is_verified', 'created_at')
    list_filter = ('role', 'is_verified', 'created_at')
    search_fields = ('user__username', 'user__email', 'bio')
    readonly_fields = ('created_at', 'updated_at')

    def role_badge(self, obj):
        colors = {
            'reader': '#gray',
            'author': '#blue',
            'editor': '#purple',
            'admin': '#red'
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            colors.get(obj.role, '#gray'),
            obj.get_role_display()
        )
    role_badge.short_description = 'Role'


@admin.register(AuthorUpgradeRequest)
class AuthorUpgradeRequestAdmin(admin.ModelAdmin):
    list_display = ('user', 'status_badge', 'created_at', 'reviewed_at')
    list_filter = ('status', 'created_at')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('created_at', 'reviewed_at', 'reviewed_by')
    actions = ['approve_request', 'reject_request']

    def status_badge(self, obj):
        colors = {
            'pending': '#FFA500',
            'approved': '#008000',
            'rejected': '#FF0000'
        }
        return format_html(
            '<span style="background-color: {}; color: white; padding: 3px 8px; border-radius: 3px;">{}</span>',
            colors.get(obj.status, '#gray'),
            obj.get_status_display()
        )
    status_badge.short_description = 'Status'

    def approve_request(self, request, queryset):
        from django.utils import timezone
        queryset.update(status='approved', reviewed_by=request.user, reviewed_at=timezone.now())
        for req in queryset:
            req.user.profile.role = 'author'
            req.user.profile.save()
    approve_request.short_description = "Approve selected requests"

    def reject_request(self, request, queryset):
        from django.utils import timezone
        queryset.update(status='rejected', reviewed_by=request.user, reviewed_at=timezone.now())
    reject_request.short_description = "Reject selected requests"
