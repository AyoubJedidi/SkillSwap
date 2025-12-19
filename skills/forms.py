from django import forms
from .models import UserSkill, SkillWanted

class UserSkillForm(forms.ModelForm):
    """
    Form for adding skills a user can teach
    """
    class Meta:
        model = UserSkill
        fields = ['skill', 'proficiency_level', 'years_of_experience', 'description']
        widgets = {
            'skill': forms.Select(attrs={'class': 'form-control'}),
            'proficiency_level': forms.Select(attrs={'class': 'form-control'}),
            'years_of_experience': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class SkillWantedForm(forms.ModelForm):
    """
    Form for adding skills a user wants to learn
    """
    class Meta:
        model = SkillWanted
        fields = ['skill', 'urgency', 'target_level', 'notes']
        labels = {
            'skill': 'Skill',
            'urgency': 'Priority',
            'target_level': 'Proficiency Goal',
            'notes': 'Reason',
        }
        help_texts = {
            'target_level': 'What level do you want to reach?',
            'notes': 'Why do you want to learn this skill?',
        }
        widgets = {
            'skill': forms.Select(attrs={'class': 'form-control'}),
            'urgency': forms.Select(attrs={'class': 'form-control'}),
            'target_level': forms.Select(attrs={'class': 'form-control'}),
            'notes': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }