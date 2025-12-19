from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Skill, SkillCategory, UserSkill, SkillWanted
from .forms import UserSkillForm, SkillWantedForm


@login_required
def my_skills(request):
    """
    View user's own skills (can teach and want to learn)
    """
    skills_can_teach = request.user.skills_can_teach.all()
    skills_want_to_learn = request.user.skills_want_to_learn.all()

    context = {
        'skills_can_teach': skills_can_teach,
        'skills_want_to_learn': skills_want_to_learn,
    }

    return render(request, 'skills/my_skills.html', context)


@login_required
def add_skill_can_teach(request):
    """
    Add a skill the user can teach
    """
    if request.method == 'POST':
        form = UserSkillForm(request.POST)
        if form.is_valid():
            user_skill = form.save(commit=False)
            user_skill.user = request.user
            user_skill.save()
            messages.success(request, f'Added {user_skill.skill.name} to your teaching skills!')
            return redirect('my_skills')
    else:
        form = UserSkillForm()

    return render(request, 'skills/add_skill_can_teach.html', {'form': form})


@login_required
def add_skill_want_to_learn(request):
    """
    Add a skill the user wants to learn
    """
    if request.method == 'POST':
        form = SkillWantedForm(request.POST)
        if form.is_valid():
            skill_wanted = form.save(commit=False)
            skill_wanted.user = request.user
            skill_wanted.save()
            messages.success(request, f'Added {skill_wanted.skill.name} to your learning goals!')
            return redirect('my_skills')
    else:
        form = SkillWantedForm()

    return render(request, 'skills/add_skill_want_to_learn.html', {'form': form})


@login_required
def delete_skill_can_teach(request, pk):
    """
    Remove a skill from user's teaching list
    """
    skill = get_object_or_404(UserSkill, pk=pk, user=request.user)
    if request.method == 'POST':
        skill_name = skill.skill.name
        skill.delete()
        messages.success(request, f'Removed {skill_name} from your teaching skills.')
        return redirect('my_skills')

    return render(request, 'skills/delete_confirm.html', {'skill': skill, 'type': 'teach'})


@login_required
def delete_skill_want_to_learn(request, pk):
    """
    Remove a skill from user's learning list
    """
    skill = get_object_or_404(SkillWanted, pk=pk, user=request.user)
    if request.method == 'POST':
        skill_name = skill.skill.name
        skill.delete()
        messages.success(request, f'Removed {skill_name} from your learning goals.')
        return redirect('my_skills')

    return render(request, 'skills/delete_confirm.html', {'skill': skill, 'type': 'learn'})


def skill_search(request):
    """
    Search for users who can teach specific skills
    """
    query = request.GET.get('q', '')
    skill_id = request.GET.get('skill')

    results = []
    skills = Skill.objects.all()

    if skill_id:
        skill = get_object_or_404(Skill, pk=skill_id)
        results = UserSkill.objects.filter(skill=skill).select_related('user', 'skill')
    elif query:
        results = UserSkill.objects.filter(skill__name__icontains=query).select_related('user', 'skill')

    categories = SkillCategory.objects.all()

    context = {
        'results': results,
        'query': query,
        'categories': categories,
        'skills': skills,
        'selected_skill': skill_id,
    }

    return render(request, 'skills/search.html', context)