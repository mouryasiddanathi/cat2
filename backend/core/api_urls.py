from django.urls import path
from . import views

urlpatterns = [
    # Auth
    path('auth/register/', views.register, name='api-register'),
    path('auth/login/', views.login, name='api-login'),
    path('auth/logout/', views.logout, name='api-logout'),

    # Current user
    path('users/me/', views.current_user, name='api-current-user'),
    path('users/me/update/', views.update_profile, name='api-update-profile'),

    # Users
    path('users/search/', views.search_users, name='api-search-users'),
    path('users/<str:username>/', views.get_user, name='api-get-user'),
    path('users/<str:username>/posts/', views.get_user_posts, name='api-user-posts'),
    path('users/<str:username>/followers/', views.get_followers, name='api-followers'),
    path('users/<str:username>/following/', views.get_following, name='api-following'),

    # Follow
    path('follow/<int:user_id>/', views.toggle_follow, name='api-toggle-follow'),

    # Posts
    path('feed/', views.feed, name='api-feed'),
    path('explore/', views.explore, name='api-explore'),
    path('posts/', views.create_post, name='api-create-post'),
    path('posts/<int:post_id>/', views.get_post, name='api-get-post'),
    path('posts/<int:post_id>/delete/', views.delete_post, name='api-delete-post'),

    # Likes
    path('posts/<int:post_id>/like/', views.toggle_like, name='api-toggle-like'),

    # Comments
    path('posts/<int:post_id>/comments/', views.get_comments, name='api-get-comments'),
    path('posts/<int:post_id>/comments/create/', views.create_comment, name='api-create-comment'),
    path('comments/<int:comment_id>/delete/', views.delete_comment, name='api-delete-comment'),
]
