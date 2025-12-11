# vistas para navegacion general del aplicativo

from django.shortcuts import render, redirect
from django.http import HttpResponseForbidden

def index(request):
    return render(request,'se_core/index.html')

def acercade(request):
    return render(request,'se_core/acercade.html')

def misionvision(request):
    return render(request,'se_core/misionvision.html')

def contactenos(request):
    return render(request,'se_core/contactenos.html')

def inicio_frm(request):
    return render(request,'se_core/inicio_frm.html')