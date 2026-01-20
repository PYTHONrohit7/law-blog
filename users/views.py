from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.views.decorators.http import require_http_methods
from django.http import HttpResponseForbidden
from .forms import CustomUserCreationForm, CustomAuthenticationForm, UserProfileForm, AuthorUpgradeRequestForm
from .models import UserProfile, AuthorUpgradeRequest


def register_view(request):
    if request.user.is_authenticated:
        return redirect('blog:home')
    
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            UserProfile.objects.get_or_create(user=user)
            login(request, user)
            return redirect('blog:home')
    else:
        form = CustomUserCreationForm()
    
    return render(request, 'users/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('blog:home')
    
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            next_url = request.GET.get('next', 'blog:home')
            return redirect(next_url)
    else:
        form = CustomAuthenticationForm()
    
    return render(request, 'users/login.html', {'form': form})


@require_http_methods(["POST"])
@login_required(login_url='users:login')
def logout_view(request):
    logout(request)
    return redirect('blog:home')


@login_required(login_url='users:login')
def profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile = user.profile
    
    # Check if viewing own profile or public profile
    if request.user == user and request.method == 'POST':
        form = UserProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('users:profile', username=username)
    else:
        form = UserProfileForm(instance=profile) if request.user == user else None
    
    context = {
        'user': user,
        'profile': profile,
        'form': form,
        'posts': user.blog_posts.filter(status='published').count() if request.user == user or profile.is_verified else 0
    }
    return render(request, 'users/profile.html', context)


@login_required(login_url='users:login')
def request_author_upgrade(request):
    # Check if user is already an author or has pending request
    if request.user.profile.role in ['author', 'editor', 'admin']:
        return HttpResponseForbidden("You are already an author or higher")
    
    # Check for existing request
    existing_request = AuthorUpgradeRequest.objects.filter(
        user=request.user,
        status__in=['pending', 'approved']
    ).first()
    
    if existing_request:
        return redirect('users:upgrade_status')
    
    if request.method == 'POST':
        form = AuthorUpgradeRequestForm(request.POST)
        if form.is_valid():
            upgrade_request = form.save(commit=False)
            upgrade_request.user = request.user
            upgrade_request.save()
            return redirect('users:upgrade_status')
    else:
        form = AuthorUpgradeRequestForm()
    
    return render(request, 'users/request_author.html', {'form': form})


@login_required(login_url='users:login')
def upgrade_status_view(request):
    upgrade_request = AuthorUpgradeRequest.objects.filter(user=request.user).first()
    return render(request, 'users/upgrade_status.html', {'upgrade_request': upgrade_request})
