from django.http import HttpResponse
from django.shortcuts import render
from .models import Blog

# Create your views here.

def post_by_category(request, category_id):
    posts = Blog.objects.filter(Category_id=category_id)
    output = "<br>".join([post.title for post in posts])
    return HttpResponse(output)

