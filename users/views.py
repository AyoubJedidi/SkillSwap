from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserRegisterForm, UserUpdateForm, ProfileUpdateForm
from .models import UserProfile


def register(request):
    """
    User registration view
    Creates new user account and logs them in
    """
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome to SkillSwap, {user.username}! Your account has been created.')
            return redirect('profile_edit')  # Redirect to complete profile
    else:
        form = UserRegisterForm()

    return render(request, 'users/register.html', {'form': form})


@login_required
def profile_view(request, username):
    """
    View a user's profile
    Shows their skills, wanted skills, and stats
    """
    user = get_object_or_404(User, username=username)
    profile = user.profile

    # Get user's skills
    skills_can_teach = user.skills_can_teach.all()
    skills_want_to_learn = user.skills_want_to_learn.all()

    # Get reviews
    reviews = user.reviews_received.all()[:5]  # Latest 5 reviews

    context = {
        'profile_user': user,
        'profile': profile,
        'skills_can_teach': skills_can_teach,
        'skills_want_to_learn': skills_want_to_learn,
        'reviews': reviews,
        'is_own_profile': request.user == user,
    }

    return render(request, 'users/profile.html', context)


@login_required
def profile_edit(request):
    """
    Edit user's own profile
    """
    if request.method == 'POST':
        user_form = UserUpdateForm(request.POST, instance=request.user)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=request.user.profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Your profile has been updated!')
            return redirect('profile', username=request.user.username)
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileUpdateForm(instance=request.user.profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }

    return render(request, 'users/profile_edit.html', context)


def browse_users(request):
    """
    Browse all users with filters
    """
    from skills.models import SkillCategory

    users = User.objects.filter(profile__available_for_exchange=True)

    # Search by location
    location = request.GET.get('location')
    if location:
        users = users.filter(profile__location__icontains=location)

    # Filter by skill category
    category = request.GET.get('category')
    if category:
        users = users.filter(skills_can_teach__skill__category__id=category).distinct()

    categories = SkillCategory.objects.all()

    context = {
        'users': users,
        'location': location,
        'categories': categories,
        'selected_category': category,
    }

    return render(request, 'users/browse.html', context)