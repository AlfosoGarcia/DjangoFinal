from django.urls import path
from . import views
urlpatterns = [
path('', views.Autenticacion ),
path('SignUp/',views.Autenticacion, name='Autenticacion'),
path('home/',views.home, name='home'),
path('profesores/',views.profesores,name='Profesores'),
path('profesores/createprofesores',views.createprofesor,name='Registrar_Profesor'),
path('materias/',views.materias,name='Materias'),
path('materias/createmateria',views.createmateria,name='Crear_Nueva_Materia'),
path('profesor/eliminar/<int:id>/', views.eliminar_profesor, name='eliminar_profesor'),
path('materia/eliminar/<int:id>/', views.elimar_materia, name='elimar_materia'),
path('logout/',views.signout, name='logout'),
path('SignIn/',views.signin, name='Login'),
path('materias/<int:id>/',views.materia_update,name='materia_update'),
path('Profesores/<int:id>/',views.profesor_update,name='profesor_update')
]