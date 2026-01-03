from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from django.contrib import messages
# Create your views here.
def cadastro(request):
    if request.method == 'POST':
        #POST
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        #Realizar validação se todos os campos estão preenchidos
        if not name or not email or not password:
            messages.error(request, 'Preencha todos os campos')
            return redirect('cadastro')
        
        # verifica se o name já existe no cadastro e redireciona para aba de login
        if User.objects.filter(username=name).exists():
            messages.error(request, 'Usuário existe faça o login')
            return redirect('login')
       
       # verifica se o email já existe no cadastro e redireciona para aba de login
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Email já cadastrado!')
            return redirect('login')
        
        
        User.objects.create_user(
            username=name, 
            email=email, 
            password=password
        )
        
        messages.success(request, "Cadastro realizado com sucesso!")
        return redirect('login')    
    
    
    return render(request, 'login/cadastro.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('name')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        messages.error(request, 'Usuário ou senha inválidos')

    return render(request, 'login/login.html')

def home(request):
    return render(request, "home.html")
    
