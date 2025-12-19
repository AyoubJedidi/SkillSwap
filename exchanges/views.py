from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from django.utils import timezone
from django.db import models
from .models import ExchangeRequest, Review
from .forms import ExchangeRequestForm, ReviewForm
from skills.models import Skill


@login_required
def create_exchange_request(request, username):
    """
    Create an exchange request to another user
    """
    receiver = get_object_or_404(User, username=username)

    if receiver == request.user:
        messages.error(request, "You cannot create an exchange request with yourself.")
        return redirect('profile', username=username)

    if request.method == 'POST':
        form = ExchangeRequestForm(request.POST)
        if form.is_valid():
            exchange = form.save(commit=False)
            exchange.requester = request.user
            exchange.receiver = receiver
            exchange.save()
            messages.success(request, f'Exchange request sent to {receiver.username}!')
            return redirect('my_exchanges')
    else:
        from skills.models import Skill
        form = ExchangeRequestForm()

        # Filter skills: user can only offer skills they can teach
        user_skill_ids = request.user.skills_can_teach.values_list('skill_id', flat=True)
        form.fields['skill_offered'].queryset = Skill.objects.filter(id__in=user_skill_ids)

        # Filter skills: user can only request skills the receiver can teach
        receiver_skill_ids = receiver.skills_can_teach.values_list('skill_id', flat=True)
        form.fields['skill_wanted'].queryset = Skill.objects.filter(id__in=receiver_skill_ids)

    context = {
        'form': form,
        'receiver': receiver,
    }

    return render(request, 'exchanges/create_request.html', context)


@login_required
def my_exchanges(request):
    """
    View all exchange requests (sent and received)
    """
    all_requests = ExchangeRequest.objects.filter(
        models.Q(requester=request.user) | models.Q(receiver=request.user)
    )
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        all_requests = all_requests.filter(status=status)
    
    # Group by status for the template
    pending_requests = all_requests.filter(status='pending')
    active_exchanges = all_requests.filter(status='accepted')
    completed_exchanges = all_requests.filter(status='completed').prefetch_related('reviews')
    
    # Add a flag to each completed exchange indicating if user has reviewed
    for exchange in completed_exchanges:
        exchange.user_has_reviewed = Review.objects.filter(exchange=exchange, reviewer=request.user).exists()

    context = {
        'pending_requests': pending_requests,
        'active_exchanges': active_exchanges,
        'completed_exchanges': completed_exchanges,
        'current_status': status,
    }

    return render(request, 'exchanges/my_exchanges.html', context)


@login_required
def exchange_detail(request, pk):
    """
    View details of a specific exchange request
    """
    exchange = get_object_or_404(ExchangeRequest, pk=pk)

    # Check permission
    if request.user not in [exchange.requester, exchange.receiver]:
        messages.error(request, "You don't have permission to view this exchange.")
        return redirect('my_exchanges')

    # Check if user has already reviewed
    has_reviewed = Review.objects.filter(exchange=exchange, reviewer=request.user).exists()

    context = {
        'exchange': exchange,
        'has_reviewed': has_reviewed,
    }

    return render(request, 'exchanges/exchange_detail.html', context)


@login_required
def accept_exchange(request, pk):
    """
    Accept an exchange request
    """
    exchange = get_object_or_404(ExchangeRequest, pk=pk, receiver=request.user, status='pending')

    if request.method == 'POST':
        exchange.status = 'accepted'
        exchange.accepted_at = timezone.now()
        exchange.save()
        messages.success(request, f'You accepted the exchange request from {exchange.requester.username}!')
        return redirect('exchange_detail', pk=pk)

    return render(request, 'exchanges/accept_confirm.html', {'exchange': exchange})


@login_required
def reject_exchange(request, pk):
    """
    Reject an exchange request
    """
    exchange = get_object_or_404(ExchangeRequest, pk=pk, receiver=request.user, status='pending')

    if request.method == 'POST':
        exchange.status = 'rejected'
        exchange.save()
        messages.info(request, 'Exchange request rejected.')
        return redirect('my_exchanges')

    return render(request, 'exchanges/reject_confirm.html', {'exchange': exchange})


@login_required
def complete_exchange(request, pk):
    """
    Mark an exchange as completed
    """
    exchange = get_object_or_404(ExchangeRequest, pk=pk, status='accepted')

    if request.user not in [exchange.requester, exchange.receiver]:
        messages.error(request, "You don't have permission to complete this exchange.")
        return redirect('my_exchanges')

    if request.method == 'POST':
        exchange.status = 'completed'
        exchange.completed_at = timezone.now()
        exchange.save()
        messages.success(request, 'Exchange marked as completed! Please leave a review.')
        return redirect('leave_review', pk=pk)

    return render(request, 'exchanges/complete_confirm.html', {'exchange': exchange})


@login_required
def leave_review(request, pk):
    """
    Leave a review for an exchange partner
    """
    exchange = get_object_or_404(ExchangeRequest, pk=pk, status='completed')

    if request.user not in [exchange.requester, exchange.receiver]:
        messages.error(request, "You don't have permission to review this exchange.")
        return redirect('my_exchanges')

    # Check if already reviewed
    if Review.objects.filter(exchange=exchange, reviewer=request.user).exists():
        messages.info(request, 'You have already reviewed this exchange.')
        return redirect('exchange_detail', pk=pk)

    # Determine who is being reviewed
    reviewed_user = exchange.receiver if request.user == exchange.requester else exchange.requester

    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.exchange = exchange
            review.reviewer = request.user
            review.reviewed_user = reviewed_user
            review.save()

            # Update user's rating
            update_user_rating(reviewed_user)

            messages.success(request, f'Thank you for reviewing {reviewed_user.username}!')
            return redirect('exchange_detail', pk=pk)
    else:
        form = ReviewForm()

    context = {
        'form': form,
        'exchange': exchange,
        'reviewed_user': reviewed_user,
    }

    return render(request, 'exchanges/leave_review.html', context)


def update_user_rating(user):
    """
    Helper function to update user's average rating
    """
    reviews = Review.objects.filter(reviewed_user=user)
    if reviews.exists():
        avg_rating = sum(r.rating for r in reviews) / reviews.count()
        user.profile.rating = round(avg_rating, 2)
        user.profile.save()