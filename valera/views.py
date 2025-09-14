from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'home.html')

# About view
def about(request):
    context = {
        'name': 'John Vincent K. Valera',  
        'student_id': '2023-09598'  
    }
    return render(request, 'about.html', context)