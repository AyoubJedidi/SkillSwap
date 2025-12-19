from django.contrib import admin
from .models import UserProfile

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'location', 'profession', 'available_for_exchange', 'rating', 'total_exchanges']
    list_filter = ['available_for_exchange', 'experience_level', 'preferred_contact']
    search_fields = ['user__username', 'location', 'profession']
    readonly_fields = ['rating', 'total_exchanges', 'created_at', 'updated_at']