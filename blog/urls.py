from django.urls import path
from . import views

app_name = 'blog'

urlpatterns = [
    # Main Pages
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('disclaimer/', views.DisclaimerView.as_view(), name='disclaimer'),
    path('write-for-us/', views.WriteForUsView.as_view(), name='write_for_us'),
    
    # Blog Content
    path('article/<slug:slug>/', views.PostDetailView.as_view(), name='post_detail'),
    path('category/<slug:slug>/', views.CategoryView.as_view(), name='category'),
    path('tag/<slug:slug>/', views.TagView.as_view(), name='tag'),
    path('search/', views.SearchView.as_view(), name='search'),
    path('author/<str:username>/', views.AuthorDetailView.as_view(), name='author_profile'),
    path('api/like/<int:post_id>/', views.LikePostView.as_view(), name='like_post'),
    
    # Author Dashboard
    path('dashboard/', views.AuthorDashboardView.as_view(), name='author_dashboard'),
    path('create/', views.CreatePostView.as_view(), name='create_post'),
]
