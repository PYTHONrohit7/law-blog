from django import forms
from django.contrib.auth.models import User
from .models import Post, Comment

class PostForm(forms.ModelForm):
    tags = forms.CharField(
        required=False,
        help_text='Enter tags separated by commas'
    )
    
    class Meta:
        model = Post
        fields = ('title', 'category', 'featured_image', 'excerpt', 'content', 'seo_title', 'seo_description')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Article Title'}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'featured_image': forms.FileInput(attrs={'class': 'form-control'}),
            'excerpt': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Brief summary'}),
            'seo_title': forms.TextInput(attrs={'class': 'form-control', 'maxlength': '60'}),
            'seo_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'maxlength': '160'}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('author_name', 'author_email', 'content')
        widgets = {
            'author_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Your Name'}),
            'author_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Your Email'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 5, 'placeholder': 'Your Comment'}),
        }


class PostSearchForm(forms.Form):
    query = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search articles...'})
    )
    category = forms.MultipleChoiceField(
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    author = forms.MultipleChoiceField(
        required=False,
        widget=forms.CheckboxSelectMultiple()
    )
    sort_by = forms.ChoiceField(
        required=False,
        choices=[
            ('-published_at', 'Newest First'),
            ('published_at', 'Oldest First'),
            ('-views_count', 'Most Viewed'),
            ('-likes_count', 'Most Liked'),
        ],
        widget=forms.Select(attrs={'class': 'form-control'})
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Category
        self.fields['category'].choices = [
            (c.slug, c.name) for c in Category.objects.all()
        ]
        self.fields['author'].choices = [
            (u.username, u.get_full_name() or u.username)
            for u in User.objects.filter(blog_posts__status='published').distinct()
        ]
