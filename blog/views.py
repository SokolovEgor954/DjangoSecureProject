from datetime import timedelta

from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import ListView, DetailView, CreateView

from .forms import CommentForm
from .models import Post, Comment

class SignUpView(CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class PostListView(ListView):
    model = Post
    context_object_name = 'post_list'
    template_name = 'post_list.html'

    def get_queryset(self):
        return Post.objects.select_related('author')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        return context

class PostDetailView(DetailView):
    model = Post
    context_object_name = 'post'
    template_name = 'post_detail.html'

    def get_queryset(self):
        return Post.objects.select_related('author').prefetch_related('comment_set__author')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CommentForm()
        return context

@login_required
def comment_view(request, post_id):
    post = get_object_or_404(Post, pk=post_id)

    time_threshold = timezone.now() - timedelta(minutes=5)
    recent_comments_count = Comment.objects.filter(
        author=request.user,
        created_at__gte=time_threshold
    ).count()

    if recent_comments_count >= 3:
        messages.error(request, "Ви перевищили ліміт коментарів. Зачекайте 5 хвилин.")
        return redirect('post_detail', pk=post.pk)

    if request.method == "POST":
        form = CommentForm(request.POST)

        if form.is_valid():
            comment = form.save(commit=False)

            comment.post = post
            comment.author = request.user

            comment.save()
            return redirect('post_detail', pk=post.pk)
        else:
            for field, errors in form.errors.items():
                for error in errors:
                    messages.error(request, error)

            return redirect('post_detail', pk=post.pk)


    return redirect('post_detail', pk=post.pk)