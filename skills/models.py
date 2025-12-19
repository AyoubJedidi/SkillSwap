from django.db import models
from django.contrib.auth.models import User


class SkillCategory(models.Model):
    """
    Categories for organizing skills (e.g., Programming, Languages, Music)
    """
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Font Awesome icon class")

    class Meta:
        verbose_name_plural = "Skill Categories"
        ordering = ['name']

    def __str__(self):
        return self.name


class Skill(models.Model):
    """
    Individual skills that can be taught/learned
    """
    name = models.CharField(max_length=100)
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name='skills')
    description = models.TextField(blank=True)

    class Meta:
        ordering = ['name']
        unique_together = ['name', 'category']

    def __str__(self):
        return f"{self.name} ({self.category.name})"


class UserSkill(models.Model):
    """
    Skills that a user CAN TEACH
    Links users to skills they're proficient in
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skills_can_teach')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)

    proficiency_level = models.CharField(max_length=20, choices=[
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ])

    years_of_experience = models.IntegerField(default=0, help_text="Years of experience with this skill")
    description = models.TextField(blank=True, help_text="Describe your experience with this skill")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'skill']

    def __str__(self):
        return f"{self.user.username} - {self.skill.name} ({self.proficiency_level})"


class SkillWanted(models.Model):
    """
    Skills that a user WANTS TO LEARN
    What they're looking to exchange for
    """
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='skills_want_to_learn')
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE)

    urgency = models.CharField(max_length=20, choices=[
        ('low', 'Low - Just curious'),
        ('medium', 'Medium - Interested'),
        ('high', 'High - Actively seeking'),
    ], default='medium')

    target_level = models.CharField(max_length=20, choices=[
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
    ], default='beginner')

    notes = models.TextField(blank=True, help_text="What specifically do you want to learn?")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['user', 'skill']
        verbose_name = "Skill Wanted"
        verbose_name_plural = "Skills Wanted"

    def __str__(self):
        return f"{self.user.username} wants to learn {self.skill.name}"