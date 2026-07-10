from django import forms
from django.forms import ModelForm
from django.utils.html import strip_tags

from .models import Post, Comment

class PostForm(ModelForm):
    class Meta:
        model = Post
        fields = ["title", "text"]

class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ["text"]

    def clean_text(self):
        text = self.cleaned_data.get('text')
        if text != strip_tags(text):
            raise forms.ValidationError("Використання HTML тегів заборонено для вашої безпеки!")
        return text