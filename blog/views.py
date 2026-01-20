from django.views import View
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, get_object_or_404, redirect
from django.db.models import Q
from django.core.paginator import Paginator
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page
from django.http import JsonResponse
from .models import Post, Category, Tag, Comment, PostLike
from .forms import PostForm, CommentForm, PostSearchForm

class HomeView(ListView):
    model = Post
    template_name = 'blog/home.html'
    context_object_name = 'posts'
    paginate_by = 6

    def get_queryset(self):
        return Post.objects.filter(status='published').order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['featured_posts'] = Post.objects.filter(
            status='published',
            is_featured=True
        ).order_by('-published_at')[:3]
        context['categories'] = Category.objects.all()
        context['recent_posts'] = Post.objects.filter(
            status='published'
        ).order_by('-published_at')[:5]
        return context


class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'
    slug_field = 'slug'
    context_object_name = 'post'

    def get_queryset(self):
        return Post.objects.filter(status='published')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        post = self.get_object()
        post.increment_views()
        context['comments'] = post.comments.filter(is_approved=True)
        context['comment_form'] = CommentForm()
        context['related_posts'] = post.get_related_posts()
        return context

    def post(self, request, *args, **kwargs):
        post = self.get_object()
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('blog:post_detail', slug=post.slug)
        return self.get(request, *args, **kwargs)


class CategoryView(ListView):
    model = Post
    template_name = 'blog/category.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        self.category = get_object_or_404(Category, slug=self.kwargs['slug'])
        return Post.objects.filter(
            category=self.category,
            status='published'
        ).order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        return context


class TagView(ListView):
    model = Post
    template_name = 'blog/tag.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        self.tag = get_object_or_404(Tag, slug=self.kwargs['slug'])
        return Post.objects.filter(
            tags=self.tag,
            status='published'
        ).order_by('-published_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['tag'] = self.tag
        return context


class SearchView(ListView):
    model = Post
    template_name = 'blog/search.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        query = self.request.GET.get('q', '')
        category = self.request.GET.getlist('category')
        author = self.request.GET.getlist('author')
        
        queryset = Post.objects.filter(status='published')
        
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query) |
                Q(excerpt__icontains=query) |
                Q(content__icontains=query) |
                Q(tags__name__icontains=query)
            ).distinct()
        
        if category:
            queryset = queryset.filter(category__slug__in=category)
        
        if author:
            queryset = queryset.filter(author__username__in=author)
        
        sort_by = self.request.GET.get('sort_by', '-published_at')
        queryset = queryset.order_by(sort_by)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['search_form'] = PostSearchForm(self.request.GET)
        context['query'] = self.request.GET.get('q', '')
        return context


class AuthorDetailView(DetailView):
    model = Post
    template_name = 'blog/author_profile.html'
    context_object_name = 'author'

    def get_object(self, queryset=None):
        from django.contrib.auth.models import User
        return get_object_or_404(User, username=self.kwargs['username'])

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        author = self.get_object()
        context['posts'] = author.blog_posts.filter(status='published').order_by('-published_at')
        return context


class LikePostView(View):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id, status='published')
        user_ip = self.get_client_ip(request)
        
        like, created = PostLike.objects.get_or_create(
            post=post,
            user_ip=user_ip
        )
        
        if created:
            post.likes_count += 1
            post.save(update_fields=['likes_count'])
            return JsonResponse({'status': 'liked', 'likes_count': post.likes_count})
        else:
            like.delete()
            post.likes_count = max(0, post.likes_count - 1)
            post.save(update_fields=['likes_count'])
            return JsonResponse({'status': 'unliked', 'likes_count': post.likes_count})

    @staticmethod
    def get_client_ip(request):
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip


class AuthorDashboardView(LoginRequiredMixin, ListView):
    model = Post
    template_name = 'blog/author_dashboard.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        return Post.objects.filter(author=self.request.user).order_by('-created_at')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['total_posts'] = self.request.user.blog_posts.count()
        context['published_posts'] = self.request.user.blog_posts.filter(status='published').count()
        context['draft_posts'] = self.request.user.blog_posts.filter(status='draft').count()
        context['submitted_posts'] = self.request.user.blog_posts.filter(status='submitted').count()
        context['total_views'] = sum(p.views_count for p in self.request.user.blog_posts.all())
        context['total_likes'] = sum(p.likes_count for p in self.request.user.blog_posts.all())
        return context


class CreatePostView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/create_post.html'

    def form_valid(self, form):
        post = form.save(commit=False)
        post.author = self.request.user
        post.status = 'draft'
        post.save()
        
        # Handle tags
        tags_str = self.request.POST.get('tags', '')
        if tags_str:
            from .models import Tag
            tags = [t.strip() for t in tags_str.split(',')]
            for tag_name in tags:
                if tag_name:
                    tag, _ = Tag.objects.get_or_create(name=tag_name)
                    post.tags.add(tag)
        
        return redirect('blog:author_dashboard')


class AboutView(View):
    """View for the About Us page"""
    def get(self, request):
        return render(request, 'blog/about.html')


class DisclaimerView(View):
    """View for the Disclaimer page"""
    def get(self, request):
        return render(request, 'blog/disclaimer.html')


class WriteForUsView(View):
    """View for the Write for Us page"""
    def get(self, request):
        return render(request, 'blog/write_for_us.html')
