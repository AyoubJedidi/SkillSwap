from django import forms
from .models import ExchangeRequest, Review

class ExchangeRequestForm(forms.ModelForm):
    """
    Form for creating skill exchange requests
    """
    class Meta:
        model = ExchangeRequest
        fields = ['skill_offered', 'skill_wanted', 'message', 'preferred_method', 'proposed_duration']
        widgets = {
            'skill_offered': forms.Select(attrs={'class': 'form-control'}),
            'skill_wanted': forms.Select(attrs={'class': 'form-control'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4,
                                             'placeholder': 'Introduce yourself and explain why you\'d like to exchange skills...'}),
            'preferred_method': forms.Select(attrs={'class': 'form-control'}),
            'proposed_duration': forms.TextInput(attrs={'class': 'form-control',
                                                        'placeholder': 'e.g., 1 hour per week for 4 weeks'}),
        }

class ReviewForm(forms.ModelForm):
    """
    Form for reviewing an exchange partner
    """
    class Meta:
        model = Review
        fields = ['rating', 'comment', 'teaching_quality', 'punctuality',
                  'communication', 'would_exchange_again']
        widgets = {
            'rating': forms.RadioSelect(choices=[(i, f"{i} {'★' * i}") for i in range(1, 6)]),
            'comment': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'teaching_quality': forms.Select(attrs={'class': 'form-control'}),
            'punctuality': forms.Select(attrs={'class': 'form-control'}),
            'communication': forms.Select(attrs={'class': 'form-control'}),
            'would_exchange_again': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }