from django.shortcuts import render
from .models import Post, Comment, Like, Follow
from django.contrib.auth.models import User
from django.shortcuts import redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from django.contrib.auth import login
from django.contrib.auth import logout

def feed(request):

    if request.method == "POST":

        if "content" in request.POST:

            content = request.POST.get("content")

            if content:
                Post.objects.create(
                    user=request.user,
                    content=content
                )

        elif "comment_text" in request.POST:

            comment_text = request.POST.get("comment_text")
            post_id = request.POST.get("post_id")

            if comment_text:

                post = Post.objects.get(id=post_id)

                Comment.objects.create(
                    post=post,
                    user=request.user,
                    comment_text=comment_text
                )

        return redirect('/')

    posts = Post.objects.all().order_by('-created_at')

    return render(
        request,
        'feed.html',
        {
            'posts': posts
        }
    )

def register(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():

            return render(
                request,
                'register.html',
                {
                    'error':
                    'Username already exists'
                }
            )

        User.objects.create_user(
            username=username,
            password=password
        )

        return redirect('/')

    return render(
        request,
        'register.html'
    )

def user_login(request):

    if request.method == "POST":

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            username=username,
            password=password
        )

        if user:

            login(request, user)

            return redirect('/')

    return render(
        request,
        'login.html'
    )

def user_logout(request):
    logout(request)
    return redirect('/login/')

def like_post(request, post_id):

    post = Post.objects.get(id=post_id)

    existing_like = Like.objects.filter(
        user=request.user,
        post=post
    )

    if not existing_like.exists():

        Like.objects.create(
            user=request.user,
            post=post
        )

    return redirect('/')

def follow_user(request, user_id):

    user_to_follow = User.objects.get(id=user_id)

    if request.user != user_to_follow:

        already_following = Follow.objects.filter(
            follower=request.user,
            following=user_to_follow
        )

        if not already_following.exists():

            Follow.objects.create(
                follower=request.user,
                following=user_to_follow
            )

    return redirect('/')