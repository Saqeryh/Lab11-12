from django.shortcuts import render

# Create your views here.

def bookmodule(request):
    return render(request, 'bookmodule/bookmodule.html')
