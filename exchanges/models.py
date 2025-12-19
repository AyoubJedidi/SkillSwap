from django.db import models
from django.contrib.auth.models import User
from skills.models import Skill


class ExchangeRequest(models.Model):
    """
    A request from one user to another for skill exchange
    User A offers skill X in exchange for learning skill Y from User B
    """
    # Who's involved
    requester = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exchange_requests_sent')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exchange_requests_received')

    # What's being exchanged
    skill_offered = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='offered_in_exchanges',
                                      help_text="Skill the requester will teach")
    skill_wanted = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name='wanted_in_exchanges',
                                     help_text="Skill the requester wants to learn")

    # Request details
    message = models.TextField(help_text="Personal message to the other user")

    status = models.CharField(max_length=20, choices=[
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ], default='pending')

    # Meeting preferences
    preferred_method = models.CharField(max_length=20, choices=[
        ('online', 'Online'),
        ('in_person', 'In Person'),
        ('either', 'Either'),
    ], default='online')

    proposed_duration = models.CharField(max_length=50, blank=True,
                                         help_text="e.g., '1 hour per week for 4 weeks'")

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.requester.username} → {self.receiver.username}: {self.skill_offered.name} ↔ {self.skill_wanted.name}"


class ExchangeSession(models.Model):
    """
    Individual sessions/meetings within an exchange
    Tracks when exchanges actually happen
    """
    exchange = models.ForeignKey(ExchangeRequest, on_delete=models.CASCADE, related_name='sessions')

    date = models.DateTimeField()
    duration_minutes = models.IntegerField(default=60)

    location = models.CharField(max_length=200, blank=True, help_text="Physical location or video call link")
    notes = models.TextField(blank=True, help_text="What was covered in this session")

    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date']

    def __str__(self):
        return f"Session for {self.exchange} on {self.date.strftime('%Y-%m-%d')}"


class Review(models.Model):
    """
    Reviews/ratings after an exchange is completed
    Both users can rate each other
    """
    exchange = models.ForeignKey(ExchangeRequest, on_delete=models.CASCADE, related_name='reviews')
    reviewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_given')
    reviewed_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='reviews_received')

    rating = models.IntegerField(choices=[
        (1, '1 - Poor'),
        (2, '2 - Fair'),
        (3, '3 - Good'),
        (4, '4 - Very Good'),
        (5, '5 - Excellent'),
    ])

    comment = models.TextField(blank=True, help_text="Share your experience")

    # Specific ratings
    teaching_quality = models.IntegerField(choices=[(i, i) for i in range(1, 6)], null=True, blank=True)
    punctuality = models.IntegerField(choices=[(i, i) for i in range(1, 6)], null=True, blank=True)
    communication = models.IntegerField(choices=[(i, i) for i in range(1, 6)], null=True, blank=True)

    would_exchange_again = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['exchange', 'reviewer']

    def __str__(self):
        return f"{self.reviewer.username} rated {self.reviewed_user.username}: {self.rating}/5"