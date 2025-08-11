from django.contrib import admin
from django.urls import path
from django.urls import include #Importar las Urls de Otras App

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('RegisterUser.urls'))
]
