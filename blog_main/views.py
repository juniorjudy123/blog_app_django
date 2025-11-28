
from django.shortcuts import render
from blogs_app.models import Blog, Category

# home logic
def home (request):
    categories = Category.objects.all()
    featured_posts = Blog.objects.filter(is_featured=True,status='Published').order_by('-updated_at')
    posts=Blog.objects.filter(is_featured=False,status='Published')
    print(posts)
    
    context ={
        'categories':categories,
        'featured_posts':featured_posts,
        'posts':posts,
    }
    
    return render(request,'home.html',context)

