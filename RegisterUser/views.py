from django.shortcuts import render
from django.http import HttpResponse, JsonResponse #llamar html para mostrar en mis vistas
from .models import Professor,Materias #Importo mi bases de datos desde el archivo models
from django.shortcuts import get_object_or_404, redirect #si no existe un objeto regresa un error 404 y no tumba la pagina
from .forms import Create_Newmateria,Create_NewProfesor,Create_Newmateriaisntance,Create_NewProfesorisntace
from django.contrib .auth .forms import UserCreationForm, AuthenticationForm
from django.contrib .auth .models import User
from django.contrib .auth import login, logout, authenticate
from django import forms
#Create your views here.

def home(request):
    tittle = 'Welcom To Django Project' #Varible creada para el html
    return render(request, 'index.html',
    {
        'tittle' : tittle
    } 
    )

def materias(request):

    materias = Materias.objects.all()
    return render(request,'./Materias/Materias.html',{
        'materias' : materias
    })


def profesores(request):
    #profesores = list(Professor.objects.values()) #Para poder mostrar los datos es necesario comnveritrlos en una lista de python
    profesor = Professor.objects.all()
    return render(request, './Profesores/Profesores.html',{
        'profesor' : profesor
    })

def createmateria(request):
    if request.method == 'GET':
     return render(request, './Materias/Create_Materia.html',
    {
        'form' : Create_Newmateria()
    })
    else:
        Materias.objects.create(tittle=request.POST['tittle'],description=request.POST['description'])
        return redirect('Materias')

def materia_update(request,id):
    if request.method == 'GET':
        materia = get_object_or_404(Materias, pk=id)
        form = Create_Newmateriaisntance(instance=materia)
        return render(request,'./Materias/materia_update.html',{'materia' : materia,'form' : form})
    else:
        materia = get_object_or_404(Materias,pk=id)
        form = Create_Newmateriaisntance(request.POST, instance=materia)
        form.save()
        return redirect('Materias')

def createprofesor(request):
    
    if request.method == 'GET':
        return render(request,'./Profesores/Create_Profesores.html',
    {
        'form' : Create_NewProfesor()
    })
    else:

        materia_id = request.POST['materia']
        materia = Materias.objects.get(id=materia_id)

        Professor.objects.create(
            name=request.POST['name'],
            username=request.POST['username'],
            correo=request.POST['correo'],
            celular=request.POST['celular'],
            password=request.POST['password'],
            materia = materia)
        return redirect('Profesores')

def profesor_update(request,id):
    if request.method == 'GET':
        profesor = get_object_or_404(Professor, pk=id)
        form = Create_NewProfesorisntace(instance=profesor)
        return render(request,'./Materias/materia_update.html',{'profesor' : profesor,'form' : form})
    else:
        profesor = get_object_or_404(Professor,pk=id)
        form = Create_NewProfesorisntace(request.POST, instance=profesor)
        form.save()
        return redirect('Profesores')

def eliminar_profesor(request, id):
    profesor = get_object_or_404(Professor, id=id)

    if request.method == 'POST':
        profesor.delete()
        return redirect('Profesores') 

    return redirect('Profesores') 
   
def elimar_materia(request, id):
    materia = get_object_or_404(Materias, id=id)

    if request.method == 'POST':
        materia.delete()
        return redirect('Materias')
    return redirect('Materias') 

def Autenticacion(request):
    if request.method == 'GET':
        return render(request, 'signUp.html',{'form' : UserCreationForm})
    else:
        if request.POST['password1'] == request.POST['password1']:
            try:
                #Register User
                user = User.objects.create_user(username=request.POST['username'],password=request.POST['password1'] )
                user.save()
                login(request,user)
                return redirect('home')
            except:
                return render(request, 'signUp.html',{
                    'form' : UserCreationForm,
                    'error': 'Usuario ya existe '
                })
        else:
             return render(request, 'signUp.html',{
                'form' : UserCreationForm,
                'error': 'Contraseña no coinciden '
            })    

def signout(request):
    logout(request)
    return redirect('home')

def ejemplo(request):

    name="vironche"
    return render(request,'ejemplo.html',{'variable':name,    'form' : UserCreationForm})

def signin(request):

    if request.method == 'GET':
        return render(request,'SignIn.html',{
            'form' : AuthenticationForm
        })
    else:
        user = authenticate(
            request,username=request.POST['username'],password=request.POST['password']
            ) 
        if user is None:
            return render(request,'SignIn.html',{
            'form' : AuthenticationForm,
            'error': 'Usuario o contraña incorrecta'
        
        })
        else:
            login(request,user)
            return redirect('home')