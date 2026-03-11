from rest_framework import generics, status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404
from .models import Post, Like, Comment, Follow, UserProfile
from .serializers import (
    UserSerializer, RegisterSerializer, PostSerializer,
    CommentSerializer, UserProfileSerializer
)


# ─── Auth ────────────────────────────────────────────────────────────────────

@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def register(request):
    serializer = RegisterSerializer(data=request.data)
    if serializer.is_valid():
        user = serializer.save()
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user, context={'request': request}).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    user = authenticate(username=username, password=password)
    if user:
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user': UserSerializer(user, context={'request': request}).data
        })
    return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


@api_view(['POST'])
def logout(request):
    request.user.auth_token.delete()
    return Response({'message': 'Logged out'})


# ─── Users ───────────────────────────────────────────────────────────────────

@api_view(['GET'])
def current_user(request):
    return Response(UserSerializer(request.user, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_user(request, username):
    user = get_object_or_404(User, username=username)
    return Response(UserSerializer(user, context={'request': request}).data)


@api_view(['PUT', 'PATCH'])
def update_profile(request):
    profile, _ = UserProfile.objects.get_or_create(user=request.user)
    user = request.user

    # Update User fields
    user.first_name = request.data.get('first_name', user.first_name)
    user.last_name = request.data.get('last_name', user.last_name)
    user.email = request.data.get('email', user.email)
    user.save()

    # Update Profile fields
    profile_data = {
        'bio': request.data.get('bio', profile.bio),
        'website': request.data.get('website', profile.website),
        'location': request.data.get('location', profile.location),
    }
    serializer = UserProfileSerializer(profile, data=profile_data, partial=True)
    if serializer.is_valid():
        serializer.save()

    return Response(UserSerializer(user, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def search_users(request):
    query = request.query_params.get('q', '')
    users = User.objects.filter(username__icontains=query)[:20]
    return Response(UserSerializer(users, many=True, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_user_posts(request, username):
    user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(author=user)
    return Response(PostSerializer(posts, many=True, context={'request': request}).data)


# ─── Follow ───────────────────────────────────────────────────────────────────

@api_view(['POST'])
def toggle_follow(request, user_id):
    target = get_object_or_404(User, id=user_id)
    if target == request.user:
        return Response({'error': 'Cannot follow yourself'}, status=status.HTTP_400_BAD_REQUEST)

    follow, created = Follow.objects.get_or_create(follower=request.user, following=target)
    if not created:
        follow.delete()
        return Response({'following': False, 'followers_count': target.followers.count()})
    return Response({'following': True, 'followers_count': target.followers.count()})


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_followers(request, username):
    user = get_object_or_404(User, username=username)
    followers = [f.follower for f in user.followers.all()]
    return Response(UserSerializer(followers, many=True, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_following(request, username):
    user = get_object_or_404(User, username=username)
    following = [f.following for f in user.following.all()]
    return Response(UserSerializer(following, many=True, context={'request': request}).data)


# ─── Posts ────────────────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def feed(request):
    if request.user.is_authenticated:
        following_ids = request.user.following.values_list('following_id', flat=True)
        posts = Post.objects.filter(author_id__in=list(following_ids) + [request.user.id])
    else:
        posts = Post.objects.all()
    return Response(PostSerializer(posts, many=True, context={'request': request}).data)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def explore(request):
    posts = Post.objects.all()
    return Response(PostSerializer(posts, many=True, context={'request': request}).data)


@api_view(['POST'])
def create_post(request):
    serializer = PostSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save(author=request.user)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_post(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    return Response(PostSerializer(post, context={'request': request}).data)


@api_view(['DELETE'])
def delete_post(request, post_id):
    post = get_object_or_404(Post, id=post_id, author=request.user)
    post.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


# ─── Likes ────────────────────────────────────────────────────────────────────

@api_view(['POST'])
def toggle_like(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
        return Response({'liked': False, 'likes_count': post.likes.count()})
    return Response({'liked': True, 'likes_count': post.likes.count()})


# ─── Comments ─────────────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def get_comments(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    comments = post.comments.all()
    return Response(CommentSerializer(comments, many=True, context={'request': request}).data)


@api_view(['POST'])
def create_comment(request, post_id):
    post = get_object_or_404(Post, id=post_id)
    serializer = CommentSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        serializer.save(author=request.user, post=post)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id, author=request.user)
    comment.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
