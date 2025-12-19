from django.contrib import admin
from .models import ExchangeRequest, ExchangeSession, Review

@admin.register(ExchangeRequest)
class ExchangeRequestAdmin(admin.ModelAdmin):
    list_display = ['requester', 'receiver', 'skill_offered', 'skill_wanted', 'status', 'created_at']
    list_filter = ['status', 'preferred_method', 'created_at']
    search_fields = ['requester__username', 'receiver__username']
    readonly_fields = ['created_at', 'updated_at', 'accepted_at', 'completed_at']

@admin.register(ExchangeSession)
class ExchangeSessionAdmin(admin.ModelAdmin):
    list_display = ['exchange', 'date', 'duration_minutes', 'completed']
    list_filter = ['completed', 'date']
    search_fields = ['exchange__requester__username', 'exchange__receiver__username']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['reviewer', 'reviewed_user', 'rating', 'would_exchange_again', 'created_at']
    list_filter = ['rating', 'would_exchange_again', 'created_at']
    search_fields = ['reviewer__username', 'reviewed_user__username']
    readonly_fields = ['created_at']