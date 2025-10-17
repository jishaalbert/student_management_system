from django.shortcuts import render,redirect, get_object_or_404
from .models import UserRegistration
def register(request):
    message = ""
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        UserRegistration.objects.create(name=name, email=email, password=password)
        message = "User registered successfully!"
        return redirect('/users/')
    return render(request, 'registration.html', {'message': message})

def home(request):
    return render(request,'home.html')

def show_users(request):
    users = UserRegistration.objects.all()  # fetch all rows from the table
    return render(request, 'show_user.html', {'users': users})

def edit_user(request, id):
    user = get_object_or_404(UserRegistration, id=id)

    if request.method == 'POST':
        user.name = request.POST.get('name')
        user.email = request.POST.get('email')
        user.password = request.POST.get('password')
        user.save()
        return redirect('show_users')  # Go back to user list after update

    return render(request, 'edit_user.html', {'user': user})

def delete_user(request, id):
    user = UserRegistration.objects.get(id=id)
    user.delete()
    return redirect('/users/')  # redirect to user list after deletion
