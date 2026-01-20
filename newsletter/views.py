from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .forms import NewsletterSubscribeForm

@require_http_methods(["POST"])
def subscribe_view(request):
    form = NewsletterSubscribeForm(request.POST)
    if form.is_valid():
        form.save()
        if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            return JsonResponse({'status': 'success', 'message': 'Successfully subscribed!'})
        return redirect('blog:home')
    
    if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
        return JsonResponse({'status': 'error', 'message': 'Email already subscribed'}, status=400)
    return redirect('blog:home')
