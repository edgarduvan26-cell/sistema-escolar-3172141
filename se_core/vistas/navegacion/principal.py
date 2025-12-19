# vistas para navegacion general del aplicativo

from django.shortcuts import render, redirect
from django.http import HttpResponse, HttpResponseForbidden

def index(request):
    return render(request,'se_core/index.html')

def acercade(request):
    return render(request,'se_core/acercade.html')

def misionvision(request):
    return render(request,'se_core/misionvision.html')

def contactenos(request):
    return render(request,'se_core/contactenos.html')

def iniciarsesion(request):
    return render(request,'se_core/inicio_frm.html')

def loginn(request):
    correo = request.POST['correo']
    clave = request.POST['clave']

    if correo == "edgar@gmail.com" and clave == "1234":
        return HttpResponse(f"Correo: {correo}, Clave: {clave}")
    else: 
        mensaje = "* Datos invalidos"
        contexto = {'mensaje': mensaje}
        return render(request, 'se_core/inicio_frm.html', contexto)