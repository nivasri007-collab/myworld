from django.http import HttpResponse
from django.http import JsonResponse
from django.shortcuts import render
# def About_Page(request):
#     return HttpResponse("Hellow World")

# def Shopping_Page(request):
#     return HttpResponse("It's my Shopping Complex")

# def Contact_Page(request):
#     data ={"Name":"Nivas"}
#     return JsonResponse(data)
# def Home_Page(request):
#     return render(request, 'home.html')

def about_page(request):
    return render(request, "about.html")