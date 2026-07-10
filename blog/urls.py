from django.urls import path
from django.views.decorators.cache import cache_page
from . import views

urlpatterns = [
    path('', cache_page(300)(views.PostListView.as_view()), name='post_list'),

    path('signup/', views.SignUpView.as_view(), name='signup'),
    path('post/<int:pk>/', views.PostDetailView.as_view(), name='post_detail'),
    path('post/<int:post_id>/comment/', views.comment_view, name='add_comment'),
]