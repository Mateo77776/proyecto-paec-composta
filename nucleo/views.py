from django.shortcuts import render

def inicio(request):
    return render(request, 'inicio.html')

def que_es(request):
    return render(request, 'que_es.html')

def para_que(request):
    return render(request, 'para_que.html')

def como_hacer(request):
    return render(request, 'como_hacer.html')

def beneficios(request):
    return render(request, 'beneficios.html')

def paec(request):
    return render(request, 'paec.html')