
from django.shortcuts import render


# home logic
def home (request):
    return render(request,'home.html')

