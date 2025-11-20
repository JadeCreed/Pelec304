from django.shortcuts import render

def home(request):
    return render(request, "core/base.html")

def about_view(request):
    return render(request, 'pages/about.html')

def contact_view(request):
    return render(request, 'pages/contact.html')
