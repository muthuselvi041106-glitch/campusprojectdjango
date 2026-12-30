from django.shortcuts import render

def home(request):
    return render(request, 'students/index.html')