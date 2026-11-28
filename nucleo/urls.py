from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('que-es/', views.que_es, name='que_es'),
    path('para-que-sirve/', views.para_que, name='para_que'),
    path('como-hacerla/', views.como_hacer, name='como_hacer'),
    path('beneficios/', views.beneficios, name='beneficios'),
    path('paec/', views.paec, name='paec'),
]