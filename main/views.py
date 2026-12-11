from django.http import request
from django.shortcuts import redirect, render
from .models import user

def home(request):
    users = user.objects.all()
    return render(request,'user/home.html', {'users': users})


def create_user(request):
    if request.method == 'POST':
        user.objects.create(
        first_name =request.POST.get('first_name'),
        last_name = request.POST.get('last_name'),
        age=request.POST.get('age'),
        phone =request.POST.get('phone'),
        )
        return redirect('home')
    return render(request, 'user/create_user.html')


def delet_user(request,user_id):
    users = user.objects.get(id=user_id)
    if request.method == 'POST':
        users.delete()
        return redirect('home')
    return render(request, 'user/delet_user.html', {'user': users})



def update_user(request,user_id):
    users = user.objects.get(id=user_id)
    if request.method == 'POST':
        users.first_name=request.POST.get('first_name')
        users.last_name=request.POST.get('last_name')
        users.age =request.POST.get('age')
        users.phone= request.POST.get('phone')
        users.save()
        return redirect('home')
    return render(request, 'user/update_user.html', {'user': users})
    
