from django.contrib import admin
from .models import SkillCategory, Skill, UserSkill, SkillWanted

@admin.register(SkillCategory)
class SkillCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'icon']
    search_fields = ['name']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'category']
    list_filter = ['category']
    search_fields = ['name']

@admin.register(UserSkill)
class UserSkillAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill', 'proficiency_level', 'years_of_experience']
    list_filter = ['proficiency_level']
    search_fields = ['user__username', 'skill__name']

@admin.register(SkillWanted)
class SkillWantedAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill', 'urgency', 'target_level']
    list_filter = ['urgency', 'target_level']
    search_fields = ['user__username', 'skill__name']