from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver


class UserProfile(models.Model):
    """
    Extended user profile with additional information
    One-to-one relationship with Django's User model
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')

    # Personal Info
    bio = models.TextField(max_length=500, blank=True, help_text="Tell others about yourself")
    location = models.CharField(max_length=100, blank=True, help_text="City, Country")
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    # Professional Info
    profession = models.CharField(max_length=100, blank=True, help_text="Your current job/role")
    experience_level = models.CharField(max_length=20, choices=[
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ], default='intermediate')

    # Contact & Portfolio
    website = models.URLField(blank=True, help_text="Personal website or portfolio")
    linkedin = models.URLField(blank=True)
    github = models.URLField(blank=True)
    cv = models.FileField(upload_to='cvs/', blank=True, null=True, help_text="Upload your CV/Resume")

    # Availability
    available_for_exchange = models.BooleanField(default=True,
                                                 help_text="Are you currently available for skill exchange?")
    preferred_contact = models.CharField(max_length=20, choices=[
        ('email', 'Email'),
        ('phone', 'Phone'),
        ('video', 'Video Call'),
        ('in_person', 'In Person'),
    ], default='email')

    # Stats
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    total_exchanges = models.IntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    class Meta:
        ordering = ['-created_at']


# Auto-create profile when user is created
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        UserProfile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()