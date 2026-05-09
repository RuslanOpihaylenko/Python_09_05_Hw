from django.shortcuts import render, redirect
from django.http import HttpResponse,HttpRequest, JsonResponse
import datetime
from django.views.decorators.csrf import csrf_exempt
from .models import Restaurent
import json
# Create your views here.

@csrf_exempt
def main(request:HttpRequest):
    if request.method == "GET":
        posts = Restaurent.objects.all()
        context = {
            "data":posts
        }
        return render(request, 'main.html', context)

    elif request.method == "POST":
        body = json.loads(request.body)
        name = body.get("name")
        specialization = body.get("specialization")
        address = body.get("address")
        website = body.get("website")
        phone_number = body.get("phone_number")

        post = Restaurent(name=name, specialization = specialization, 
                          address = address, website = website, phone_number = phone_number)
        post.save()
        return JsonResponse({"name":name, "specialization":specialization, 
                          "address":address, "website":website, "phone_number":phone_number}, status=201)
    
def delete_restaurant(request, id):
    post = Restaurent.objects.get(id=id)
    post.delete()

    return redirect("/")

@csrf_exempt
def edit_restaurant(request, id):
    post = Restaurent.objects.get(id=id)

    if request.method == "GET":
        context = {
            "post": post
        }
        return render(request, "edit.html", context)

    elif request.method == "POST":
        body = json.loads(request.body)

        post.name = body.get("name")
        post.specialization = body.get("specialization")
        post.address = body.get("address")
        post.website = body.get("website")
        post.phone_number = body.get("phone_number")

        post.save()

        return JsonResponse({"message":"updated"})
def search(request):
    query = request.GET.get("q", "").strip()

    if query:
        posts = Restaurent.objects.filter(
            specialization__icontains=query
        )
    else:
        posts = Restaurent.objects.all()

    context = {
        "data": posts,
        "query": query
    }

    return render(request, "main.html", context)